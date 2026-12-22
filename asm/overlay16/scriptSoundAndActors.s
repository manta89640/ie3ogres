.public ov16_02119C94
.public ov16_02119C9C
.public MI_CpuFill8
.public _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
.public _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
.public sprintf
.public _ZN11AudioPlayer12FUN_0202ceb0EiPKc
.public _ZN11AudioPlayer12FUN_0202b7f0Ev
.public gAudioPlayer
.public _ZN11AudioPlayer10playEffectEi
.public _ZN18CSceneScriptThread21findPreviousEventByIDEP12SScriptEventt
.public _ZN11AudioPlayer10stopEffectEim
.public _ZN11AudioPlayer12FUN_0202cf00Ei
.public _ZN11AudioPlayer12FUN_0202bfb8EiPcl
.public _ZN11AudioPlayer5sleepEm
.public _ZN11AudioPlayer12FUN_0202d060Ei
.public _ZN11AudioPlayer12FUN_0202c364Eill
.public _ZN11AudioPlayer12FUN_0202c4acEil
.public _ZN11AudioPlayer12FUN_0202c44cEil
.public _ZN11AudioPlayer12FUN_0202c5a4Ei
.public _ZN11AudioPlayer16requestBgmByNameEiPcl
.public _ZN11AudioPlayer12FUN_0202b7b4Ev
.public _ZN11AudioPlayer12FUN_0202c314Eill
.public _ZN11AudioPlayer10openStreamEiPKca
.public _ZN11AudioPlayer10playStreamEiPKc
.public _ZN11AudioPlayer10stopStreamEil
.public _ZN11AudioPlayer12FUN_0202d6c4Ei
.public FUN_02035c98
.public FUN_020362b0
.public FUN_02035db0
.public FUN_02035d64
.public FUN_02035dec
.public FUN_02035e30
.public FUN_02035e74
.public FUN_02035fe4
.public FUN_020361b8
.public FUN_0203620c
.public FUN_02036248
.public FUN_02036590
.public _ZN15CSceneDirection12getBallFlagsEi
.public FUN_0203664c

	.include "/macros/function.inc"
	.text
	arm_func_start FUN_ov16_021038b4
FUN_ov16_021038b4: ; 0x021038B4
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r5, r1
	ldrsb r3, [r5, #0xb]
	mov r6, r0
	mov r4, r2
	cmp r3, #0
	beq _021038E0
	cmp r3, #1
	beq _02103924
	b _02103944
_021038E0:
	add r2, sp, #0
	bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	beq _02103904
	ldr r0, [r6, #0x15c]
	cmp r0, #0
	beq _02103944
_02103904:
	ldr r1, [sp]
	ldr r2, [sp, #4]
	ldr r0, _02103968 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202ceb0EiPKc
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02103944
_02103924:
	ldr r0, _02103968 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202b7f0Ev
	cmp r0, #0
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02103944:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_02103968: .word gAudioPlayer
	arm_func_end FUN_ov16_021038b4

	arm_func_start FUN_ov16_0210396c
FUN_ov16_0210396c: ; 0x0210396C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021039AC
	cmp r0, #1
	beq _02103A1C
	b _02103A68
_021039AC:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02103A68
	ldr r2, [sp]
	ldr r1, [sp, #4]
	ldr r0, [r5]
	orr r1, r1, r2, lsl #14
	str r1, [r5, #0xc]
	ldr r2, [sp, #8]
	ldr r1, _02103A8C ; =0x00003015
	str r2, [r5, #0x10]
	ldr r2, [sp, #0xc]
	str r2, [r5, #0x18]
	ldr r2, [sp, #0x10]
	str r2, [r5, #0x1c]
	strh r1, [r0, #4]
	ldr r0, [r5, #0x18]
	cmp r0, #0
	moveq r0, #1
	streq r0, [r5, #0x1c]
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02103A1C:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02103A68
	ldr r1, [r5, #0xc]
	ldr r0, _02103A90 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	ldr r0, [r5, #0x1c]
	ldr r1, [r5, #0x18]
	subs r0, r0, #1
	str r0, [r5, #0x1c]
	ldreqsb r0, [r5, #0xb]
	str r1, [r5, #0x10]
	moveq r1, #1
	addeq r0, r0, #1
	streqb r1, [r5, #0xa]
	streqb r0, [r5, #0xb]
_02103A68:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02103A8C: .word 0x00003015
_02103A90: .word gAudioPlayer
	arm_func_end FUN_ov16_0210396c

	arm_func_start FUN_ov16_02103a94
FUN_ov16_02103a94: ; 0x02103A94
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x84
	add r4, sp, #4
	mov r10, r0
	str r2, [sp]
	mov r8, #0
	mov r9, r1
	mov r0, r4
	mov r1, r8
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r9, #0xb]
	cmp r0, #0
	beq _02103AE4
	cmp r0, #1
	addeq r0, r0, #1
	moveq r1, #1
	streqb r1, [r9, #0xa]
	streqb r0, [r9, #0xb]
	b _02103BA4
_02103AE4:
	mov r0, r10
	mov r1, r9
	mov r2, r4
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r9, #4]
	ldr r1, [sp, #4]
	ldr r0, [sp, #8]
	mov r6, r9
	cmp r9, #0
	orr r7, r0, r1, lsl #14
	beq _02103B98
	ldr r4, _02103BCC ; =gAudioPlayer
	ldr r5, _02103BD0 ; =0x00003015
	mov r11, r8
_02103B1C:
	mov r0, r10
	mov r1, r6
	mov r2, r5
	bl _ZN18CSceneScriptThread21findPreviousEventByIDEP12SScriptEventt
	mov r6, r0
	cmp r7, #0
	beq _02103B90
	ldr r0, [sp, #8]
	ldr r1, [r6, #0xc]
	cmp r0, #0
	beq _02103B68
	cmp r1, r7
	bne _02103B90
	ldr r0, _02103BCC ; =gAudioPlayer
	mov r2, #0
	bl _ZN11AudioPlayer10stopEffectEim
	mov r0, #1
	strb r0, [r6, #0xa]
	b _02103B98
_02103B68:
	ldr r0, [sp, #4]
	cmp r0, r1, asr #14
	bne _02103B80
	mov r0, r4
	mov r2, r11
	bl _ZN11AudioPlayer10stopEffectEim
_02103B80:
	ldr r0, [r10, #0x138]
	add r8, r8, #1
	cmp r8, r0
	beq _02103B98
_02103B90:
	cmp r6, #0
	bne _02103B1C
_02103B98:
	ldrsb r0, [r9, #0xb]
	add r0, r0, #1
	strb r0, [r9, #0xb]
_02103BA4:
	ldr r0, [sp]
	cmp r0, #0
	ldrnesb r1, [r9, #0xa]
	strne r1, [r0]
	ldrsb r0, [r9, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02103BCC: .word gAudioPlayer
_02103BD0: .word 0x00003015
	arm_func_end FUN_ov16_02103a94

	arm_func_start FUN_ov16_02103bd4
FUN_ov16_02103bd4: ; 0x02103BD4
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02103C18
	cmp r0, #1
	moveq r0, #1
	streqb r0, [r5, #0xa]
	b _02103C44
_02103C18:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldr r0, _02103C68 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202cf00Ei
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02103C44:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02103C68: .word gAudioPlayer
	arm_func_end FUN_ov16_02103bd4

	arm_func_start FUN_ov16_02103c6c
FUN_ov16_02103c6c: ; 0x02103C6C
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r5, r1
	ldrsb r3, [r5, #0xb]
	mov r6, r0
	mov r4, r2
	cmp r3, #0
	beq _02103C98
	cmp r3, #1
	beq _02103D1C
	b _02103D40
_02103C98:
	add r2, sp, #0
	bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
	ldr r0, [r6, #0x150]
	cmp r0, #0
	beq _02103CB8
	ldr r0, [r6, #0x15c]
	cmp r0, #0
	beq _02103D40
_02103CB8:
	ldr r1, [sp]
	ldr r6, _02103D64 ; =gAudioPlayer
	str r1, [r5, #0xc]
	ldr r3, [sp, #8]
	ldr r2, [sp, #4]
	mov r0, r6
	add r3, r3, #1
	bl _ZN11AudioPlayer12FUN_0202bfb8EiPcl
	mov r0, r6
	mov r1, #8
	bl _ZN11AudioPlayer5sleepEm
	ldr r0, [sp, #0xc]
	cmp r0, #1
	moveq r0, #1
	streqb r0, [r5, #0xa]
	beq _02103D0C
	ldr r0, [sp, #4]
	ldrsb r0, [r0]
	cmp r0, #0
	moveq r0, #1
	streqb r0, [r5, #0xa]
_02103D0C:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02103D40
_02103D1C:
	ldr r1, [r5, #0xc]
	ldr r0, _02103D64 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202d060Ei
	cmp r0, #0
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02103D40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_02103D64: .word gAudioPlayer
	arm_func_end FUN_ov16_02103c6c

	arm_func_start FUN_ov16_02103d68
FUN_ov16_02103d68: ; 0x02103D68
	stmfd sp!, {r4, r5, r6, lr}
	sub sp, sp, #0x80
	mov r5, r1
	ldrsb r3, [r5, #0xb]
	mov r6, r0
	mov r4, r2
	cmp r3, #0
	beq _02103D94
	cmp r3, #1
	beq _02103DD4
	b _02103E40
_02103D94:
	add r2, sp, #0
	bl _ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02103E40
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r1, [sp, #4]
	add r0, r0, #1
	str r1, [r5, #0x10]
	ldr r1, [sp, #8]
	str r1, [r5, #0x14]
	ldr r1, [sp, #0xc]
	str r1, [r5, #0x18]
	strb r0, [r5, #0xb]
_02103DD4:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02103E40
	ldr r0, [r5, #0x18]
	cmp r0, #2
	bne _02103E0C
	ldr r1, [r5, #0xc]
	ldr r0, _02103E64 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202d060Ei
	cmp r0, #0
	beq _02103E40
_02103E0C:
	ldr r0, [r5, #0x18]
	mov r2, #0
	cmp r0, #1
	ldr r1, [r5, #0xc]
	ldr r3, [r5, #0x14]
	ldr r0, _02103E64 ; =gAudioPlayer
	subeq r2, r2, #1
	bl _ZN11AudioPlayer12FUN_0202c364Eill
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02103E40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, pc}
_02103E64: .word gAudioPlayer
	arm_func_end FUN_ov16_02103d68

	arm_func_start FUN_ov16_02103e68
FUN_ov16_02103e68: ; 0x02103E68
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02103EA8
	cmp r0, #1
	beq _02103EEC
	b _02103F28
_02103EA8:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02103F28
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r1, [sp, #4]
	add r0, r0, #1
	str r1, [r5, #0x10]
	ldr r1, [sp, #8]
	str r1, [r5, #0x14]
	strb r0, [r5, #0xb]
_02103EEC:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02103F28
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x14]
	ldr r0, _02103F4C ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202c4acEil
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02103F28:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02103F4C: .word gAudioPlayer
	arm_func_end FUN_ov16_02103e68

	arm_func_start FUN_ov16_02103f50
FUN_ov16_02103f50: ; 0x02103F50
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02103F90
	cmp r0, #1
	beq _02103FC8
	b _02104004
_02103F90:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r1, [sp, #4]
	add r0, r0, #1
	str r1, [r5, #0x10]
	ldr r1, [sp, #8]
	str r1, [r5, #0x14]
	strb r0, [r5, #0xb]
_02103FC8:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02104004
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x14]
	ldr r0, _02104028 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202c44cEil
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104004:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02104028: .word gAudioPlayer
	arm_func_end FUN_ov16_02103f50

	arm_func_start FUN_ov16_0210402c
FUN_ov16_0210402c: ; 0x0210402C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0xa0
	add r8, sp, #0x20
	mov r9, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	ldr r7, _02104194 ; =gAudioPlayer
	bl MI_CpuFill8
	ldrsb r0, [r6, #0xb]
	cmp r0, #0
	beq _02104074
	cmp r0, #1
	beq _02104150
	b _02104170
_02104074:
	mov r0, r9
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r0, [sp, #0x28]
	cmp r0, #0
	beq _021040AC
	ldr r0, _02104194 ; =gAudioPlayer
	mov r1, r4
	bl _ZN11AudioPlayer12FUN_0202c5a4Ei
	cmp r0, #0
	movne r0, #1
	strne r0, [r6, #0xc]
_021040AC:
	ldr r2, [sp, #0x20]
	cmp r2, #0
	beq _021040DC
	add r8, sp, #0
	ldr r1, _02104198 ; =0x02119C94
	mov r0, r8
	bl sprintf
	mov r1, #0
	ldr r0, _02104194 ; =gAudioPlayer
	mov r2, r8
	mov r3, r1
	bl _ZN11AudioPlayer16requestBgmByNameEiPcl
_021040DC:
	ldr r2, [sp, #0x24]
	cmp r2, #0
	beq _0210410C
	add r8, sp, #0
	ldr r1, _0210419C ; =0x02119C9C
	mov r0, r8
	bl sprintf
	ldr r0, _02104194 ; =gAudioPlayer
	mov r2, r8
	mov r1, #1
	mov r3, #0
	bl _ZN11AudioPlayer16requestBgmByNameEiPcl
_0210410C:
	ldr r0, [r6, #0xc]
	cmp r0, #0
	beq _02104140
	ldr r1, [sp, #0x20]
	mov r0, r7
	mov r2, r4
	mov r3, r4
	bl _ZN11AudioPlayer12FUN_0202c364Eill
	ldr r1, [sp, #0x24]
	mov r0, r7
	mov r2, r4
	mov r3, r4
	bl _ZN11AudioPlayer12FUN_0202c364Eill
_02104140:
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
	b _02104170
_02104150:
	ldr r0, _02104194 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202b7b4Ev
	cmp r0, #0
	ldrnesb r0, [r6, #0xb]
	movne r1, #1
	strneb r1, [r6, #0xa]
	addne r0, r0, #1
	strneb r0, [r6, #0xb]
_02104170:
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	ldrsb r0, [r6, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0xa0
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02104194: .word gAudioPlayer
_02104198: .word ov16_02119C94
_0210419C: .word ov16_02119C9C
	arm_func_end FUN_ov16_0210402c

	arm_func_start FUN_ov16_021041a0
FUN_ov16_021041a0: ; 0x021041A0
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021041E0
	cmp r0, #1
	beq _02104210
	b _02104250
_021041E0:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r1, [sp, #4]
	add r0, r0, #1
	str r1, [r5, #0x10]
	strb r0, [r5, #0xb]
_02104210:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02104250
	mov r2, #0
	ldr r1, [r5, #0xc]
	ldr r0, _02104274 ; =gAudioPlayer
	mov r3, r2
	bl _ZN11AudioPlayer12FUN_0202c314Eill
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104250:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02104274: .word gAudioPlayer
	arm_func_end FUN_ov16_021041a0

	arm_func_start FUN_ov16_02104278
FUN_ov16_02104278: ; 0x02104278
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r7, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r6, #0xb]
	cmp r0, #0
	beq _021042C4
	cmp r0, #1
	beq _0210430C
	cmp r0, #2
	beq _02104340
	b _02104354
_021042C4:
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	str r4, [r6, #0xc]
	ldr r1, [sp, #8]
	ldr r0, _02104378 ; =gAudioPlayer
	str r1, [r6, #0x10]
	ldr r1, [sp, #0xc]
	ldr r2, [sp, #4]
	mov r3, r1, lsl #0x18
	mov r1, r4
	mov r3, r3, asr #0x18
	bl _ZN11AudioPlayer10openStreamEiPKca
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
_0210430C:
	ldr r1, [r6, #0x10]
	ldr r0, [r7, #0x178]
	sub r0, r1, r0
	str r0, [r6, #0x10]
	cmp r0, #0
	bgt _02104354
	ldr r1, [r6, #0xc]
	ldr r0, _02104378 ; =gAudioPlayer
	mov r2, #0
	bl _ZN11AudioPlayer10playStreamEiPKc
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
_02104340:
	ldrsb r0, [r6, #0xb]
	mov r1, #1
	strb r1, [r6, #0xa]
	add r0, r0, #1
	strb r0, [r6, #0xb]
_02104354:
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	ldrsb r0, [r6, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02104378: .word gAudioPlayer
	arm_func_end FUN_ov16_02104278

	arm_func_start FUN_ov16_0210437c
FUN_ov16_0210437c: ; 0x0210437C
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021043BC
	cmp r0, #1
	beq _021043F4
	b _02104430
_021043BC:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r1, [sp, #4]
	add r0, r0, #1
	str r1, [r5, #0x10]
	ldr r1, [sp, #8]
	str r1, [r5, #0x14]
	strb r0, [r5, #0xb]
_021043F4:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	str r0, [r5, #0x10]
	cmp r0, #0
	bgt _02104430
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x14]
	ldr r0, _02104454 ; =gAudioPlayer
	bl _ZN11AudioPlayer10stopStreamEil
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104430:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02104454: .word gAudioPlayer
	arm_func_end FUN_ov16_0210437c

	arm_func_start FUN_ov16_02104458
FUN_ov16_02104458: ; 0x02104458
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x80
	add r8, sp, #0
	mov r6, r0
	mov r4, r2
	mov r7, #0
	mov r5, r1
	mov r0, r8
	mov r1, r7
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021044A4
	cmp r0, #1
	beq _021044D8
	cmp r0, #2
	beq _021044F8
	b _02104520
_021044A4:
	mov r0, r6
	mov r1, r5
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	ldrsb r1, [r5, #0xb]
	str r0, [r5, #4]
	str r7, [r5, #0xc]
	ldr r2, [sp, #4]
	add r0, r1, #1
	str r2, [r5, #0x10]
	ldr r1, [sp, #8]
	str r1, [r5, #0x14]
	strb r0, [r5, #0xb]
_021044D8:
	ldr r1, [r5, #0xc]
	ldr r0, _02104544 ; =gAudioPlayer
	bl _ZN11AudioPlayer12FUN_0202d6c4Ei
	cmp r0, #0
	bne _02104520
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_021044F8:
	ldr r1, [r5, #0x10]
	ldr r0, [r6, #0x178]
	sub r0, r1, r0
	cmp r0, #0
	str r0, [r5, #0x10]
	ldrlesb r0, [r5, #0xb]
	movle r1, #1
	strleb r1, [r5, #0xa]
	addle r0, r0, #1
	strleb r0, [r5, #0xb]
_02104520:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_02104544: .word gAudioPlayer
	arm_func_end FUN_ov16_02104458

	arm_func_start FUN_ov16_02104548
FUN_ov16_02104548: ; 0x02104548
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104590
	cmp r0, #1
	beq _021045DC
	cmp r0, #2
	beq _02104608
	b _02104630
_02104590:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #8]
	bl FUN_02035c98
	cmp r0, #0
	moveq r0, #1
	streqb r0, [r5, #0xa]
_021045CC:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02104630
_021045DC:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x10
	bne _02104630
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_02035db0
	b _021045CC
_02104608:
	ldr r0, [r7]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #2
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02104630:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104548

	arm_func_start FUN_ov16_02104654
FUN_ov16_02104654: ; 0x02104654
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104694
	cmp r0, #1
	beq _021046CC
	b _021046E0
_02104694:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	bl FUN_02035d64
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_021046CC:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_021046E0:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104654

	arm_func_start FUN_ov16_02104704
FUN_ov16_02104704: ; 0x02104704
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104744
	cmp r0, #1
	beq _02104780
	b _02104794
_02104744:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r1, [sp]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	str r2, [r5, #0x10]
	ldr r0, [r7]
	ldr r3, [sp, #8]
	bl FUN_02035dec
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104780:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104794:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104704

	arm_func_start FUN_ov16_021047b8
FUN_ov16_021047b8: ; 0x021047B8
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r7, sp, #4
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021047F8
	cmp r0, #1
	beq _02104844
	b _02104858
_021047F8:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02035e30
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104844:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104858:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_021047b8

	arm_func_start FUN_ov16_0210487c
FUN_ov16_0210487c: ; 0x0210487C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x94
	add r8, sp, #0x14
	mov r7, r0
	mov r5, r2
	mov r4, #0
	mov r6, r1
	mov r0, r8
	mov r1, r4
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r6, #0xb]
	cmp r0, #0
	beq _021048C0
	cmp r0, #1
	beq _02104928
	b _02104950
_021048C0:
	mov r0, r7
	mov r1, r6
	mov r2, r8
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r6, #4]
	ldr r0, [sp, #0x14]
	str r0, [r6, #0xc]
	ldr r0, [sp, #0x18]
	str r0, [r6, #0x10]
	ldr r0, [sp, #0x1c]
	str r0, [sp]
	ldr r0, [sp, #0x20]
	str r0, [sp, #4]
	ldr r0, [sp, #0x24]
	str r0, [sp, #8]
	ldr r0, [sp, #0x28]
	str r0, [sp, #0xc]
	str r4, [sp, #0x10]
	ldr r0, [r7]
	ldr r1, [r6, #0xc]
	ldr r2, [r6, #0x10]
	ldr r3, [sp, #0x2c]
	bl FUN_02035e74
	ldrsb r0, [r6, #0xb]
	add r0, r0, #1
	strb r0, [r6, #0xb]
_02104928:
	ldr r0, [r7]
	ldr r1, [r6, #0xc]
	ldr r2, [r6, #0x10]
	bl FUN_020362b0
	tst r0, #0x100
	ldreqsb r0, [r6, #0xb]
	moveq r1, #1
	streqb r1, [r6, #0xa]
	addeq r0, r0, #1
	streqb r0, [r6, #0xb]
_02104950:
	cmp r5, #0
	ldrnesb r0, [r6, #0xa]
	strne r0, [r5]
	ldrsb r0, [r6, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x94
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	arm_func_end FUN_ov16_0210487c

	arm_func_start FUN_ov16_02104974
FUN_ov16_02104974: ; 0x02104974
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r7, sp, #4
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _021049B4
	cmp r0, #1
	beq _02104A00
	b _02104A28
_021049B4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02035fe4
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104A00:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x200
	ldreqsb r0, [r5, #0xb]
	moveq r1, #1
	streqb r1, [r5, #0xa]
	addeq r0, r0, #1
	streqb r0, [r5, #0xb]
_02104A28:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104974

	arm_func_start FUN_ov16_02104a4c
FUN_ov16_02104a4c: ; 0x02104A4C
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r7, sp, #4
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104A8C
	cmp r0, #1
	beq _02104B00
	b _02104B40
_02104A8C:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	beq _02104AB8
	ldr r0, [r6, #0x15c]
	cmp r0, #0
	beq _02104B40
_02104AB8:
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0xc]
	str r0, [r5, #0x14]
	ldr r3, [sp, #0x10]
	str r0, [sp]
	cmp r3, #0
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	beq _02104AF0
	b _02104AF4
_02104AF0:
	ldr r3, [r6, #0x13c]
_02104AF4:
	bl FUN_020361b8
	ldrsb r0, [r5, #0xb]
	b _02104B38
_02104B00:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #0x10
	bne _02104B40
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [r5, #0x14]
	bl FUN_0203620c
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
_02104B38:
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104B40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104a4c

	arm_func_start FUN_ov16_02104b64
FUN_ov16_02104b64: ; 0x02104B64
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x84
	add r7, sp, #4
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104BA4
	cmp r0, #1
	beq _02104BFC
	b _02104C40
_02104BA4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02104C40
	ldr r0, [sp, #4]
	str r0, [r5, #0xc]
	ldr r0, [sp, #8]
	str r0, [r5, #0x10]
	ldr r0, [sp, #0x10]
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	ldr r3, [sp, #0xc]
	bl FUN_02036248
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104BFC:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #4
	bne _02104C2C
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #8
	bne _02104C40
_02104C2C:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104C40:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x84
	ldmfd sp!, {r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104b64

	arm_func_start FUN_ov16_02104c64
FUN_ov16_02104c64: ; 0x02104C64
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x80
	add r7, sp, #0
	mov r6, r0
	mov r5, r1
	mov r4, r2
	mov r0, r7
	mov r1, #0
	mov r2, #0x80
	bl MI_CpuFill8
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104CA4
	cmp r0, #1
	beq _02104CE8
	b _02104D2C
_02104CA4:
	mov r0, r6
	mov r1, r5
	mov r2, r7
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r6, #0x150]
	cmp r0, #0
	bne _02104D2C
	ldr r1, [sp]
	ldrsb r0, [r5, #0xb]
	str r1, [r5, #0xc]
	ldr r2, [sp, #4]
	add r0, r0, #1
	mov r1, #1
	str r2, [r5, #0x10]
	strb r1, [r5, #9]
	strb r0, [r5, #0xb]
_02104CE8:
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #4
	bne _02104D18
	ldr r0, [r6]
	ldr r1, [r5, #0xc]
	ldr r2, [r5, #0x10]
	bl FUN_020362b0
	tst r0, #8
	bne _02104D2C
_02104D18:
	ldrsb r0, [r5, #0xb]
	mov r1, #1
	strb r1, [r5, #0xa]
	add r0, r0, #1
	strb r0, [r5, #0xb]
_02104D2C:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104c64

	arm_func_start FUN_ov16_02104d50
FUN_ov16_02104d50: ; 0x02104D50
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
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	beq _02104D98
	cmp r0, #1
	beq _02104DE8
	cmp r0, #2
	beq _02104E0C
	b _02104E30
_02104D98:
	mov r0, r7
	mov r1, r5
	mov r2, r6
	bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
	str r0, [r5, #4]
	ldr r0, [r7, #0x150]
	cmp r0, #0
	beq _02104DC4
	ldr r0, [r7, #0x15c]
	cmp r0, #0
	beq _02104E30
_02104DC4:
	ldr r1, [sp]
	str r1, [r5, #0x10]
	ldr r0, [r7]
	ldr r2, [sp, #4]
	bl FUN_02036590
_02104DD8:
	ldrsb r0, [r5, #0xb]
	add r0, r0, #1
	strb r0, [r5, #0xb]
	b _02104E30
_02104DE8:
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl _ZN15CSceneDirection12getBallFlagsEi
	tst r0, #0x10
	bne _02104E30
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl FUN_0203664c
	b _02104DD8
_02104E0C:
	ldr r0, [r7]
	ldr r1, [r5, #0x10]
	bl _ZN15CSceneDirection12getBallFlagsEi
	tst r0, #2
	ldrnesb r0, [r5, #0xb]
	movne r1, #1
	strneb r1, [r5, #0xa]
	addne r0, r0, #1
	strneb r0, [r5, #0xb]
_02104E30:
	cmp r4, #0
	ldrnesb r0, [r5, #0xa]
	strne r0, [r4]
	ldrsb r0, [r5, #0xa]
	cmp r0, #0
	movne r0, #1
	moveq r0, #0
	add sp, sp, #0x80
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_ov16_02104d50
