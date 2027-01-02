
	.include "/macros/function.inc"
	.include "/include/scenedirection.inc"
.public FUN_020375c4
.public FUN_020379cc
.public FUN_02037c58
.public FUN_02038600
.public FUN_02038670
.public FUN_02038bac
.public _ZN15CSceneDirection17releaseEncountHudEv
.public FUN_02039868
.public _ZN15CSceneDirection14releaseTpGaugeEv
.public FUN_0203a058
.public FUN_0203a51c
.public FUN_0203ab80
.public FUN_0203ad60
.public FUN_0203addc
.public FUN_0203b888
.public FUN_0203de60
.public _Z21SceneDirTriggerEffectPvi
.public unk_0208C364
.public unk_0208C36C
.public unk_0208C37C
.public unk_0208FC3C
.public unk_0208FCB8
.public unk_0208FCF8
.public unk_0208FD04
.public unk_0208FD0C
.public unk_0208FD14
.public unk_0208FD34
.public unk_0208FD4C
.public unk_0208FD64
.public unk_0208FD7C
.public unk_0208FD90
.public unk_0208FD98
.public unk_0208FDA0
.public unk_0208FDA8
.public unk_0208FDB0
.public unk_0208FDB8
.public unk_0208FDCC
.public unk_0208FDD4
.public unk_0208FDDC
.public unk_0208FDE4
.public unk_0208FDEC
.public unk_0208FDF4
.public unk_0208FDFC
.public unk_0208FE00
.public unk_0208FE08

    .text
	arm_func_start _ZN15CSceneDirectionC1Ev
_ZN15CSceneDirectionC1Ev: ; 0x0202FFA4
	stmfd sp!, {r4, r5, r6, lr}
	mov r6, r0
	add r0, r6, #0x348
	mov r5, #0
	mov r4, #0x1c
	mov r1, r5
	mov r2, r4
	add r0, r0, #0x1000
	bl MI_CpuFill8
	add r0, r6, #0x32c
	mov r1, r5
	mov r2, r4
	add r0, r0, #0x1000
	bl MI_CpuFill8
	add r0, r6, #0x3d0
	mov r1, r5
	add r0, r0, #0x1000
	mov r2, #0x10
	bl MI_CpuFill8
	add r0, r6, #0x870
	mov r1, r5
	add r0, r0, #0x2000
	mov r2, #0x900
	bl MI_CpuFill8
	mov r0, r6
	ldmfd sp!, {r4, r5, r6, pc}
	arm_func_end _ZN15CSceneDirectionC1Ev

	arm_func_start _ZN15CSceneDirectionD1Ev
_ZN15CSceneDirectionD1Ev: ; 0x0203000C
	bx lr
	arm_func_end _ZN15CSceneDirectionD1Ev

	arm_func_start _ZN15CSceneDirection10updateKeysEtt
_ZN15CSceneDirection10updateKeysEtt: ; 0x02030010
	add r3, r0, #0x4000
	ldr r3, [r3, #0x280]
	add r0, r0, #0x4200
	strh r1, [r0, #0x5c]
	cmp r3, #0
	ldrneh r1, [r0, #0x5c]
	strh r2, [r0, #0x5e]
	orrne r1, r1, #0x4000
	strneh r1, [r0, #0x5c]
	mov r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection10updateKeysEtt

	arm_func_start _ZN15CSceneDirection8updateTPEP6TPData
_ZN15CSceneDirection8updateTPEP6TPData: ; 0x0203003C
	stmfd sp!, {r3, r4, r5, lr}
	add r3, r0, #0x4000
	mov r2, #0
	str r2, [r3, #0x27c]
	str r2, [r3, #0x280]
	ldrh r2, [r1, #4]
	cmp r2, #1
	bne _020300C8
	ldrh r4, [r1]
	add r2, r0, #0x4200
	strh r4, [r2, #0x60]
	ldrh r4, [r1, #2]
	strh r4, [r2, #0x62]
	ldrh r4, [r1, #4]
	strh r4, [r2, #0x64]
	ldrh r4, [r1, #6]
	strh r4, [r2, #0x66]
	ldrh r1, [r1, #6]
	cmp r1, #0
	ldreq r1, [r3, #0x278]
	cmpeq r1, #0
	bne _020300BC
	ldrh lr, [r2, #0x60]
	ldrh r12, [r2, #0x62]
	ldrh r5, [r2, #0x64]
	ldrh r4, [r2, #0x66]
	mov r1, #1
	strh lr, [r2, #0x68]
	strh r12, [r2, #0x6a]
	strh r5, [r2, #0x6c]
	strh r4, [r2, #0x6e]
	str r1, [r3, #0x27c]
_020300BC:
	add r0, r0, #0x4000
	mov r1, #1
	b _02030108
_020300C8:
	ldr r1, [r3, #0x278]
	cmp r1, #0
	beq _02030100
	add r1, r0, #0x4200
	ldrh r5, [r1, #0x60]
	ldrh r4, [r1, #0x62]
	ldrh lr, [r1, #0x64]
	ldrh r12, [r1, #0x66]
	mov r2, #1
	strh r5, [r1, #0x70]
	strh r4, [r1, #0x72]
	strh lr, [r1, #0x74]
	strh r12, [r1, #0x76]
	str r2, [r3, #0x280]
_02030100:
	add r0, r0, #0x4000
	mov r1, #0
_02030108:
	str r1, [r0, #0x278]
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN15CSceneDirection8updateTPEP6TPData

	arm_func_start FUN_02030114
FUN_02030114: ; 0x02030114
	stmfd sp!, {r3, r4, r5, lr}
	ldr r4, [sp, #0x10]
	ldr lr, [sp, #0x14]
	cmp r1, #4
	mov r12, #0
	addls pc, pc, r1, lsl #2
	b _02030258
_02030130: ; jump table
	b _02030144 ; case 0
	b _02030170 ; case 1
	b _0203018C ; case 2
	b _020301B8 ; case 3
	b _02030204 ; case 4
_02030144:
	add r1, r0, #0x4000
	ldr r1, [r1, #0x278]
	cmp r1, #0
	beq _02030258
	add r0, r0, #0x4200
	ldrh r1, [r0, #0x60]
	cmp r1, r2
	ldrgeh r0, [r0, #0x62]
	cmpge r0, r3
	blt _02030258
	b _0203024C
_02030170:
	add r0, r0, #0x4200
	ldrh r1, [r0, #0x68]
	cmp r1, r2
	ldrgeh r0, [r0, #0x6a]
	cmpge r0, r3
	blt _02030258
	b _0203024C
_0203018C:
	add r1, r0, #0x4000
	ldr r1, [r1, #0x278]
	cmp r1, #0
	bne _02030258
	add r0, r0, #0x4200
	ldrh r1, [r0, #0x70]
	cmp r1, r2
	ldrgeh r0, [r0, #0x72]
	cmpge r0, r3
	blt _02030258
	b _0203024C
_020301B8:
	add r1, r0, #0x4000
	ldr r1, [r1, #0x278]
	cmp r1, #0
	beq _02030258
	add r0, r0, #0x4200
	ldrh r5, [r0, #0x68]
	cmp r5, r2
	ldrgeh r1, [r0, #0x6a]
	cmpge r1, r3
	blt _02030258
	cmp r5, r4
	cmple r1, lr
	bgt _02030258
	ldrh r1, [r0, #0x60]
	cmp r1, r2
	ldrgeh r0, [r0, #0x62]
	cmpge r0, r3
	blt _02030258
	b _0203024C
_02030204:
	add r1, r0, #0x4000
	ldr r1, [r1, #0x278]
	cmp r1, #0
	bne _02030258
	add r0, r0, #0x4200
	ldrh r5, [r0, #0x68]
	cmp r5, r2
	ldrgeh r1, [r0, #0x6a]
	cmpge r1, r3
	blt _02030258
	cmp r5, r4
	cmple r1, lr
	bgt _02030258
	ldrh r1, [r0, #0x70]
	cmp r1, r2
	ldrgeh r0, [r0, #0x72]
	cmpge r0, r3
	blt _02030258
_0203024C:
	cmp r1, r4
	cmple r0, lr
	movle r12, #1
_02030258:
	mov r0, r12
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_02030114

	arm_func_start _ZN15CSceneDirection4initEv
_ZN15CSceneDirection4initEv: ; 0x02030260
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x28
	ldr r5, _0203039C ; =0x0208FCB8
	add r4, sp, #0xc
	mov r8, r0
	mov r6, r4
	ldmia r5!, {r0, r1, r2, r3}
	stmia r4!, {r0, r1, r2, r3}
	ldmia r5, {r0, r1, r2}
	stmia r4, {r0, r1, r2}
	mov r7, #0
	ldr r2, _020303A0 ; =0x0000131C
	mov r1, r7
	add r0, r8, #0x10
	bl MI_CpuFill8
	add r0, r8, #0x348
	mov r4, #0x1c
	add r0, r0, #0x1000
	mov r1, r7
	mov r2, r4
	bl MI_CpuFill8
	add r0, r8, #0x32c
	mov r2, r4
	add r0, r0, #0x1000
	mov r1, r7
	bl MI_CpuFill8
	add r0, r8, #0x3d0
	add r0, r0, #0x1000
	mov r1, r7
	mov r2, #0x10
	bl MI_CpuFill8
	add r0, r8, #0x870
	add r0, r0, #0x2000
	mov r1, r7
	mov r2, #0x900
	bl MI_CpuFill8
	add r0, r8, #0xf0
	add r0, r0, #0x2000
	mov r1, r7
	mov r2, #0x780
	bl MI_CpuFill8
	mov r5, r7
	mov r4, #5
	ldr r10, _020303A4 ; =0x0209A200
	ldr r9, _020303A8 ; =g3DPlaneCtrl
	b _02030344
_02030318:
	ldr r3, [r6, r7, lsl #2]
	ldr r2, [r10]
	ldr r0, [r9]
	mov r1, r4
	str r5, [sp]
	str r5, [sp, #4]
	str r5, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	add r1, r8, r7, lsl #2
	str r0, [r1, #0x14]
	add r7, r7, #1
_02030344:
	cmp r7, #7
	blt _02030318
	add r0, r8, #0x3f0
	add r0, r0, #0x1000
	mov r1, #0
	mov r2, #0x30
	bl MI_CpuFill8
	ldr r0, _020303A8 ; =g3DPlaneCtrl
	mov r1, #8
	ldr r0, [r0]
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r8, #0x1000
	ldr r2, _020303AC ; =g3DSpriteCtrl
	str r0, [r1, #0x3e4]
	ldr r0, [r2]
	mov r1, #0x20
	bl FUN_ov16_021169b0
	add r1, r8, #0x1000
	str r0, [r1, #0x3ec]
	add sp, sp, #0x28
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203039C: .word unk_0208FCB8
_020303A0: .word 0x0000131C
_020303A4: .word gSceneArchives
_020303A8: .word g3DPlaneCtrl
_020303AC: .word g3DSpriteCtrl
	arm_func_end _ZN15CSceneDirection4initEv

	arm_func_start _ZN15CSceneDirection13reloadSpritesEv
_ZN15CSceneDirection13reloadSpritesEv: ; 0x020303B0
	ldr r12, _020303B8 ; =FUN_020326e8
	bx r12
_020303B8: .word FUN_020326e8
	arm_func_end _ZN15CSceneDirection13reloadSpritesEv

	arm_func_start _ZN15CSceneDirection16releaseResourcesEv
_ZN15CSceneDirection16releaseResourcesEv: ; 0x020303BC
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl FUN_02031a2c
	mov r0, r4
	bl FUN_02032d34
	mov r0, r4
	bl FUN_020362e0
	ldr r0, _02030434 ; =0x02099F44
	ldr r0, [r0]
	cmp r0, #0
	beq _020303F0
	mov r0, r4
	bl FUN_ov131_0214bd84
_020303F0:
	mov r0, r4
	bl FUN_02036934
	mov r0, r4
	bl FUN_02037170
	mov r0, r4
	bl FUN_020375c4
	mov r0, r4
	bl FUN_020359c0
	mov r0, r4
	bl FUN_02038600
	mov r0, r4
	bl _ZN15CSceneDirection17releaseEncountHudEv
	mov r0, r4
	bl _ZN15CSceneDirection14releaseTpGaugeEv
	mov r0, r4
	bl FUN_0203ad60
	ldmfd sp!, {r4, pc}
_02030434: .word gUtilLogic
	arm_func_end _ZN15CSceneDirection16releaseResourcesEv

	arm_func_start _ZN15CSceneDirection10saveRecordEPv
_ZN15CSceneDirection10saveRecordEPv: ; 0x02030438
	stmfd sp!, {r4, lr}
	mov r4, #0
	mov r2, #0x48
_02030444:
	mla r3, r4, r2, r0
	add r3, r3, #0x2000
	ldr r12, [r3, #0x870]
	add lr, r1, r4, lsl #4
	str r12, [r1, r4, lsl #4]
	ldr r12, [r3, #0x874]
	add r4, r4, #1
	str r12, [lr, #4]
	ldr r12, [r3, #0x898]
	cmp r4, #0x20
	str r12, [lr, #8]
	ldr r3, [r3, #0x89c]
	str r3, [lr, #0xc]
	blt _02030444
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN15CSceneDirection10saveRecordEPv

	arm_func_start _ZN15CSceneDirection10loadRecordEPv
_ZN15CSceneDirection10loadRecordEPv: ; 0x02030480
	stmfd sp!, {r3, r4, r5, lr}
	add r2, r0, #0x870
	mov r4, #0
	add r5, r2, #0x2000
	mov r3, r4
_02030494:
	ldr r2, [r1, r4, lsl #4]
	add lr, r1, r4, lsl #4
	str r2, [r5]
	ldr r12, [lr, #4]
	add r4, r4, #1
	str r12, [r5, #4]
	ldr r2, [lr, #8]
	cmp r12, #0
	str r2, [r5, #0x28]
	ldr r2, [lr, #0xc]
	str r2, [r5, #0x2c]
	strh r3, [r5, #0xa]
	ldrneh r2, [r5, #0xa]
	orrne r2, r2, #1
	strneh r2, [r5, #0xa]
	cmp r4, #0x20
	add r5, r5, #0x48
	blt _02030494
	bl FUN_02037c58
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN15CSceneDirection10loadRecordEPv

	arm_func_start _ZN15CSceneDirection5startEP14CScreenManageri
_ZN15CSceneDirection5startEP14CScreenManageri: ; 0x020304E4
	stmfd sp!, {r4, r5, r6, lr}
	mov r4, r0
	mov r0, r1
	mov r6, r2
	str r1, [r4]
	mov r5, #1
	bl _ZN14CScreenManager15getCurSceneMainEv
	str r0, [r4, #4]
	bl _Z14GetCurrentModev
	cmp r0, #2
	beq _0203052C
	cmp r0, #3
	beq _02030524
	cmp r0, #0x6b
	beq _02030530
	b _02030538
_02030524:
	mov r0, #0x84
	b _0203053C
_0203052C:
	b _02030530
_02030530:
	mov r0, #0x36
	b _0203053C
_02030538:
	mov r0, #0x83
_0203053C:
	str r0, [r4, #8]
	str r5, [r4, #0xc]
	mov r0, r4
	mov r1, r6
	bl FUN_02032e30
	ldr r0, _02030580 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _02030570
	mov r1, #1
	mov r0, r4
	mov r2, r1
	bl _Z21SceneDirTriggerEffectPvi
_02030570:
	add r0, r4, #0x4000
	mov r1, #0
	strb r1, [r0, #0x254]
	ldmfd sp!, {r4, r5, r6, pc}
_02030580: .word gUtilGame
	arm_func_end _ZN15CSceneDirection5startEP14CScreenManageri

	arm_func_start _ZN15CSceneDirection4stopEv
_ZN15CSceneDirection4stopEv: ; 0x02030584
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl FUN_02031a2c
	mov r0, r4
	bl FUN_02032f3c
	mov r0, r4
	bl FUN_020362e0
	ldr r0, _0203062C ; =0x02099F44
	ldr r0, [r0]
	cmp r0, #0
	beq _020305B8
	mov r0, r4
	bl FUN_ov131_0214bd84
_020305B8:
	mov r0, r4
	bl FUN_02036934
	mov r0, r4
	bl FUN_02037170
	mov r0, r4
	bl FUN_020375c4
	mov r0, r4
	bl FUN_020359c0
	mov r0, r4
	bl FUN_02038600
	mov r0, r4
	bl _ZN15CSceneDirection17releaseEncountHudEv
	mov r0, r4
	bl _ZN15CSceneDirection14releaseTpGaugeEv
	mov r0, r4
	bl FUN_0203ad60
	ldr r0, _02030630 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _0203061C
	bl _Z14GetCurrentModev
	cmp r0, #2
	bne _0203061C
	mov r0, r4
	bl FUN_0203b888
_0203061C:
	ldr r0, _02030634 ; =g3DMagicCamera
	ldr r0, [r0]
	bl FUN_02052928
	ldmfd sp!, {r4, pc}
_0203062C: .word gUtilLogic
_02030630: .word gUtilGame
_02030634: .word g3DMagicCamera
	arm_func_end _ZN15CSceneDirection4stopEv

	arm_func_start _ZN15CSceneDirection6updateEv
_ZN15CSceneDirection6updateEv: ; 0x02030638
	stmfd sp!, {r4, lr}
	ldr r1, _02030730 ; =gDeltaTime
	mov r4, r0
	ldr r2, [r1]
	add r1, r4, #0x1000
	str r2, [r1, #0x3e0]
	bl FUN_02031b1c
	mov r0, r4
	bl FUN_0203ab80
	add r1, r4, #0x4200
	add r0, r4, #0x4000
	ldrh r2, [r1, #0x5c]
	ldr r1, _02030734 ; =0x000003F3
	ldr r3, [r0, #0x280]
	and r1, r2, r1
	mov r0, r4
	orr r1, r3, r1
	bl FUN_02033148
	mov r0, r4
	bl FUN_02035a3c
	mov r0, r4
	bl FUN_02036348
	ldr r0, _02030738 ; =0x02099F44
	ldr r0, [r0]
	cmp r0, #0
	beq _020306A8
	mov r0, r4
	bl FUN_ov131_0214bdd0
_020306A8:
	mov r0, r4
	bl FUN_02036998
	mov r0, r4
	bl FUN_020371cc
	mov r0, r4
	bl FUN_02038670
	mov r0, r4
	bl FUN_02039868
	mov r0, r4
	bl FUN_0203a058
	mov r0, r4
	bl FUN_0203a51c
	mov r0, r4
	bl FUN_0203de60
	ldr r0, _0203073C ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _0203071C
	bl _ZN9CUtilGame15hasThinkManagerEv
	cmp r0, #0
	beq _0203071C
	bl _Z14GetCurrentModev
	cmp r0, #2
	bne _0203071C
	bl _ZN5Movie9GetStatusEv
	cmp r0, #0
	bne _0203071C
	mov r0, r4
	bl FUN_0203addc
_0203071C:
	mov r0, r4
	bl FUN_020379cc
	mov r0, r4
	bl FUN_02038bac
	ldmfd sp!, {r4, pc}
_02030730: .word gDeltaTime
_02030734: .word 0x000003F3
_02030738: .word gUtilLogic
_0203073C: .word gUtilGame
	arm_func_end _ZN15CSceneDirection6updateEv

	arm_func_start FUN_02030740
FUN_02030740: ; 0x02030740
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	cmp r0, #0
	mov r6, #0
	bls _02030788
	mov r7, r3, asr #0x1f
_02030754:
	sub r12, r1, r2
	umull r4, lr, r12, r3
	mla lr, r12, r7, lr
	mov r12, r12, asr #0x1f
	adds r5, r4, #0x800
	mla lr, r12, r3, lr
	adc r4, lr, #0
	mov r5, r5, lsr #0xc
	orr r5, r5, r4, lsl #20
	add r6, r6, #1
	cmp r6, r0
	add r2, r2, r5
	blo _02030754
_02030788:
	mov r0, r2
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
	arm_func_end FUN_02030740

	arm_func_start _ZN15CSceneDirection13requestScreenEii
_ZN15CSceneDirection13requestScreenEii: ; 0x02030790
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x40
	mov r9, r0
	ldr r0, [r9]
	mov r8, r1
	mov r7, r2
	ldr r10, _02030F40 ; =0x020A9C40
	ldr r4, _02030F44 ; =0x0209A454
	mov r6, #1
	mov r5, #0
	bl _ZN14CScreenManager15getCurSceneMainEv
	add r1, r9, #0x1000
	str r0, [r1, #0x3e8]
	cmp r8, #0x24
	addls pc, pc, r8, lsl #2
	b _02030F38
_020307D0: ; jump table
	b _02030F38 ; case 0
	b _02030864 ; case 1
	b _020308A0 ; case 2
	b _020308B8 ; case 3
	b _020308E8 ; case 4
	b _02030900 ; case 5
	b _02030930 ; case 6
	b _02030960 ; case 7
	b _020309DC ; case 8
	b _02030A4C ; case 9
	b _02030A7C ; case 10
	b _02030BD8 ; case 11
	b _02030A64 ; case 12
	b _02030C3C ; case 13
	b _02030C0C ; case 14
	b _02030C54 ; case 15
	b _02030AF4 ; case 16
	b _02030B30 ; case 17
	b _02030B68 ; case 18
	b _02030BA0 ; case 19
	b _02030F38 ; case 20
	b _02030A14 ; case 21
	b _02030880 ; case 22
	b _02030F38 ; case 23
	b _02030CC4 ; case 24
	b _02030CF4 ; case 25
	b _02030D50 ; case 26
	b _02030D80 ; case 27
	b _020309C4 ; case 28
	b _02030DB0 ; case 29
	b _02030DFC ; case 30
	b _02030E28 ; case 31
	b _02030E40 ; case 32
	b _02030AB8 ; case 33
	b _02030E98 ; case 34
	b _02030ED8 ; case 35
	b _02030F10 ; case 36
_02030864:
	str r6, [r4, #0x24]
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x60
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030880:
	mov r0, #5
	str r0, [r4, #0x24]
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x60
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020308A0:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x85
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020308B8:
	ldr r5, [r9]
	mov r4, #0x86
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020308E8:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x88
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030900:
	ldr r5, [r9]
	mov r4, #0x89
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030930:
	ldr r5, [r9]
	mov r4, #0x61
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030960:
	cmp r7, #0
	bne _02030974
	ldr r0, _02030F48 ; =g2DAdventureLogic
	mov r1, r5
	b _0203097C
_02030974:
	ldr r0, _02030F48 ; =g2DAdventureLogic
	mov r1, r6
_0203097C:
	ldr r0, [r0]
	bl _ZN17C2DAdventureLogic22setSkipRouteExitResultEi
	ldr r0, _02030F48 ; =g2DAdventureLogic
	mov r1, r7
	ldr r0, [r0]
	bl _ZN17C2DAdventureLogic14setRouteCursorEi
	ldr r5, [r9]
	mov r4, #0x8a
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, #1
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020309C4:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x8f
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020309DC:
	mov r1, r5
	str r1, [r4, #8]
	strb r1, [r4, #0xc]
	mov r0, #2
	str r0, [r4, #4]
	strb r1, [r4, #0x1e]
	strb r1, [r4, #0x1f]
	strb r1, [r4, #0x20]
	strb r1, [r4, #0x1d]
	ldr r0, [r9]
	mov r2, #0x5f
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030A14:
	mov r1, r5
	str r1, [r4, #8]
	strb r1, [r4, #0xc]
	mov r0, #3
	str r0, [r4, #4]
	strb r1, [r4, #0x1e]
	strb r1, [r4, #0x1f]
	strb r1, [r4, #0x20]
	strb r1, [r4, #0x1d]
	ldr r0, [r9]
	mov r2, #0x5f
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030A4C:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x64
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030A64:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x65
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030A7C:
	ldr r0, _02030F40 ; =0x020A9C40
	mov r1, r7
	bl FUN_020460f0
	ldr r5, [r9]
	mov r4, #0x66
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030AB8:
	ldr r0, _02030F40 ; =0x020A9C40
	mov r1, r7
	bl FUN_020460f0
	ldr r5, [r9]
	mov r4, #0x7b
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030AF4:
	ldr r0, _02030F40 ; =0x020A9C40
	orr r1, r7, #0x80000000
	bl FUN_020460f0
	ldr r5, [r9]
	mov r4, #0x66
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030B30:
	ldr r0, _02030F40 ; =0x020A9C40
	mov r1, r7
	bl FUN_020460f0
	ldr r4, [r9]
	mov r1, r5
	mov r0, r4
	mov r2, #0x6c
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r4
	mov r1, r6
	mov r2, #0x5d
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030B68:
	ldr r0, _02030F40 ; =0x020A9C40
	mov r1, r7
	bl FUN_020460f0
	ldr r4, [r9]
	mov r1, r5
	mov r0, r4
	mov r2, #0x6b
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r4
	mov r2, r5
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030BA0:
	ldr r0, _02030F40 ; =0x020A9C40
	mov r1, r7
	bl FUN_020460f0
	ldr r4, [r9]
	mov r1, r5
	mov r0, r4
	mov r2, #0x6e
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r4
	mov r1, r6
	mov r2, #0x5d
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030BD8:
	strb r7, [r4, #0x3a]
	ldr r5, [r9]
	mov r4, #0x8b
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030C0C:
	ldr r5, [r9]
	mov r4, #0x8c
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030C3C:
	ldr r0, [r9]
	mov r1, r5
	mov r2, #0x68
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030C54:
	ldr r3, _02030F4C ; =0x0208FCF8
	add r5, sp, #0
	mov r2, #5
_02030C60:
	ldrb r0, [r3, #1]
	ldrb r1, [r3], #2
	subs r2, r2, #1
	strb r0, [r5, #1]
	strb r1, [r5], #2
	bne _02030C60
	mvn r5, #0
	add r1, sp, #0
	mov r0, r10
	mov r2, r5
	bl _ZN9CRpgWorld17setDestinationMapEPKci
	mov r1, #0
	strh r7, [r10]
	str r1, [r4]
	ldr r0, [r9]
	mov r2, #0x5e
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	ldr r0, _02030F50 ; =0x020AF81C
	mov r1, r5
	mov r2, r5
	bl _ZN11CPlayLoader13setNextScenesE9SceneTypeS0_
	add r0, r9, #0x1000
	add sp, sp, #0x40
	str r5, [r0, #0x3e8]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030CC4:
	ldr r5, [r9]
	mov r4, #0x87
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030CF4:
	bl _Z14GetUserTeamIdxv
	strb r6, [r4, #0x2e]
	strb r6, [r4, #0x2f]
	mov r1, r5
	strb r1, [r4, #0x30]
	strb r1, [r4, #0x31]
	strb r1, [r4, #0x32]
	strb r1, [r4, #0x33]
	strb r0, [r4, #0x28]
	strb r1, [r4, #0x29]
	strb r6, [r4, #0x2a]
	strb r1, [r4, #0x2b]
	ldr r5, [r9]
	mov r4, #0x5a
	mov r0, r5
	mov r2, r4
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030D50:
	ldr r5, [r9]
	mov r4, #0x72
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030D80:
	ldr r5, [r9]
	mov r4, #0x73
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030DB0:
	ldr r5, [r9]
	mov r4, #0x61
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r1, r6
	mov r2, r4
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	sub r4, r6, #2
	ldr r0, _02030F50 ; =0x020AF81C
	mov r1, r4
	mov r2, r4
	bl _ZN11CPlayLoader13setNextScenesE9SceneTypeS0_
	add r0, r9, #0x1000
	add sp, sp, #0x40
	str r4, [r0, #0x3e8]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030DFC:
	ldr r4, [r9]
	mov r1, r5
	mov r0, r4
	mov r2, #0x3d
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	mov r0, r4
	mov r2, r5
	mov r1, r6
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030E28:
	ldr r0, [r9]
	mov r1, r6
	mov r2, #0x83
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030E40:
	ldr r7, [r9]
	mov r1, r5
	mov r0, r7
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	mov r0, r7
	mov r1, r6
	bl _ZN14CScreenManager8popSceneE12EngineSelect
	sub r6, r6, #2
	ldr r0, _02030F50 ; =0x020AF81C
	mov r1, r6
	mov r2, r6
	bl _ZN11CPlayLoader13setNextScenesE9SceneTypeS0_
	add r0, r9, #0x1000
	str r6, [r0, #0x3e8]
	strb r5, [r4, #0x34]
	strh r5, [r4, #0x2c]
	strb r5, [r4, #0x35]
	strb r5, [r4, #0x36]
	strb r5, [r4, #0x37]
	add sp, sp, #0x40
	strb r5, [r4, #0x38]
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030E98:
	ldr r0, _02030F48 ; =g2DAdventureLogic
	mov r1, r7
	ldr r0, [r0]
	bl _ZN17C2DAdventureLogic14setRouteCursorEi
	ldr r5, [r9]
	mov r4, #0x8e
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030ED8:
	mov r1, r5
	str r1, [r4, #8]
	strb r1, [r4, #0xc]
	mov r0, #4
	str r0, [r4, #4]
	strb r1, [r4, #0x1e]
	strb r6, [r4, #0x1f]
	strb r1, [r4, #0x20]
	strb r1, [r4, #0x1d]
	ldr r0, [r9]
	mov r2, #0x5f
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030F10:
	ldr r5, [r9]
	mov r4, #0x79
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
	mov r0, r5
	mov r2, r4
	mov r1, r6
	bl _ZN14CScreenManager9pushSceneE12EngineSelect9SceneType
_02030F38:
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02030F40: .word gRpgWorld
_02030F44: .word gSceneParams
_02030F48: .word g2DAdventureLogic
_02030F4C: .word unk_0208FCF8
_02030F50: .word gPlayLoader
	arm_func_end _ZN15CSceneDirection13requestScreenEii

	arm_func_start _ZN15CSceneDirection19isScreenRequestDoneEv
_ZN15CSceneDirection19isScreenRequestDoneEv: ; 0x02030F54
	stmfd sp!, {r4, lr}
	mov r4, r0
	bl _ZN8Graphics17IsAnyScreenFadingEv
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r4, pc}
	add r0, r4, #0x1000
	ldr r0, [r0, #0x3e8]
	cmp r0, #0
	movlt r0, #1
	ldmltfd sp!, {r4, pc}
	ldr r0, [r4]
	bl _ZN14CScreenManager15getCurSceneMainEv
	add r1, r4, #0x1000
	ldr r1, [r1, #0x3e8]
	cmp r1, r0
	moveq r0, #1
	movne r0, #0
	ldmfd sp!, {r4, pc}
	arm_func_end _ZN15CSceneDirection19isScreenRequestDoneEv

	arm_func_start _ZN15CSceneDirection16requestPlaySceneEv
_ZN15CSceneDirection16requestPlaySceneEv: ; 0x02030FA0
	stmfd sp!, {r4, lr}
	bl _Z14GetCurrentModev
	cmp r0, #2
	ldmnefd sp!, {r4, pc}
	ldr r4, _02030FD8 ; =0x020AF81C
	mov r0, r4
	bl _ZN11CPlayLoader10clearQueueEv
	ldr r3, _02030FDC ; =0x020B581C
	mov r2, #0
	mov r0, r4
	mov r1, #0x3d
	str r2, [r3, #0x220]
	bl _ZN11CPlayLoader13setNextScenesE9SceneTypeS0_
	ldmfd sp!, {r4, pc}
_02030FD8: .word gPlayLoader
_02030FDC: .word unk_020B581C
	arm_func_end _ZN15CSceneDirection16requestPlaySceneEv

	arm_func_start _ZN15CSceneDirection11switchSceneEi
_ZN15CSceneDirection11switchSceneEi: ; 0x02030FE0
	stmfd sp!, {r4, r5, r6, lr}
	mov r6, r0
	cmp r1, #0
	beq _02031004
	cmp r1, #1
	beq _0203100C
	cmp r1, #2
	ldreq r5, [r6, #0xc]
	b _02031010
_02031004:
	ldr r5, [r6, #4]
	b _02031010
_0203100C:
	ldr r5, [r6, #8]
_02031010:
	mov r4, #0
	ldr r0, _02031044 ; =0x020AF81C
	mov r1, r4
	bl _ZN11CPlayLoader10setEnabledEi
	ldr r0, [r6]
	mov r1, r4
	mov r2, r5
	bl _ZN14CScreenManager12setNextSceneE12EngineSelect9SceneType
	ldr r0, [r6]
	ldr r1, [r0]
	ldr r1, [r1, #0x34]
	blx r1
	ldmfd sp!, {r4, r5, r6, pc}
_02031044: .word gPlayLoader
	arm_func_end _ZN15CSceneDirection11switchSceneEi

	arm_func_start _ZN15CSceneDirection17isSceneSwitchDoneEv
_ZN15CSceneDirection17isSceneSwitchDoneEv: ; 0x02031048
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r0
	bl _ZN8Graphics17IsAnyScreenFadingEv
	cmp r0, #0
	movne r0, #0
	ldmnefd sp!, {r3, r4, r5, pc}
	ldr r0, [r5]
	bl _ZN14CScreenManager15getCurSceneMainEv
	mov r4, r0
	ldr r0, [r5]
	bl _ZN14CScreenManager16getNextSceneMainEv
	cmp r4, r0
	moveq r0, #1
	movne r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN15CSceneDirection17isSceneSwitchDoneEv

	arm_func_start _ZN15CSceneDirection6fadeInEii
_ZN15CSceneDirection6fadeInEii: ; 0x02031084
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r1
	mov r4, r2
	cmp r5, #0x20
	bgt _020310C4
	bge _02031118
	cmp r5, #0x12
	bgt _0203114C
	cmp r5, #0x10
	blt _0203114C
	beq _020310E0
	cmp r5, #0x11
	beq _0203110C
	cmp r5, #0x12
	beq _02031110
	b _0203114C
_020310C4:
	cmp r5, #0x21
	bgt _020310D4
	beq _02031144
	b _0203114C
_020310D4:
	cmp r5, #0x22
	beq _02031148
	b _0203114C
_020310E0:
	ldr r0, _020311B4 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _020310FC
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _02031104
_020310FC:
	bl _ZN8Graphics15BlackOutScreensEv
	b _0203114C
_02031104:
	bl _ZN8Graphics12BlackOutMainEv
	b _0203114C
_0203110C:
	b _02031104
_02031110:
	bl _ZN8Graphics11BlackOutSubEv
	b _0203114C
_02031118:
	ldr r0, _020311B4 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _02031134
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _0203113C
_02031134:
	bl _ZN8Graphics15WhiteOutScreensEv
	b _0203114C
_0203113C:
	bl _ZN8Graphics12WhiteOutMainEv
	b _0203114C
_02031144:
	b _0203113C
_02031148:
	bl _ZN8Graphics11WhiteOutSubEv
_0203114C:
	ands r0, r5, #0xf
	beq _02031168
	cmp r0, #1
	beq _0203119C
	cmp r0, #2
	beq _020311A8
	ldmfd sp!, {r3, r4, r5, pc}
_02031168:
	ldr r0, _020311B4 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _02031184
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _02031190
_02031184:
	mov r0, r4
	bl _ZN8Graphics13FadeInScreensEl
	ldmfd sp!, {r3, r4, r5, pc}
_02031190:
	mov r0, r4
	bl _ZN8Graphics10FadeInMainEl
	ldmfd sp!, {r3, r4, r5, pc}
_0203119C:
	mov r0, r4
	bl _ZN8Graphics10FadeInMainEl
	ldmfd sp!, {r3, r4, r5, pc}
_020311A8:
	mov r0, r4
	bl _ZN8Graphics9FadeInSubEl
	ldmfd sp!, {r3, r4, r5, pc}
_020311B4: .word gUtilGame
	arm_func_end _ZN15CSceneDirection6fadeInEii

	arm_func_start _ZN15CSceneDirection7fadeOutEii
_ZN15CSceneDirection7fadeOutEii: ; 0x020311B8
	stmfd sp!, {r4, lr}
	mov r4, r2
	cmp r1, #0x12
	bgt _0203120C
	bge _02031270
	cmp r1, #0x10
	bgt _02031200
	bge _02031230
	cmp r1, #2
	ldmgtfd sp!, {r4, pc}
	cmp r1, #0
	ldmltfd sp!, {r4, pc}
	beq _02031230
	cmp r1, #1
	beq _02031264
	cmp r1, #2
	beq _02031270
	ldmfd sp!, {r4, pc}
_02031200:
	cmp r1, #0x11
	beq _02031264
	ldmfd sp!, {r4, pc}
_0203120C:
	cmp r1, #0x21
	bgt _02031224
	bge _020312B0
	cmp r1, #0x20
	beq _0203127C
	ldmfd sp!, {r4, pc}
_02031224:
	cmp r1, #0x22
	beq _020312BC
	ldmfd sp!, {r4, pc}
_02031230:
	ldr r0, _020312C8 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _0203124C
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _02031258
_0203124C:
	mov r0, r4
	bl _ZN8Graphics16FadeScreensBlackEl
	ldmfd sp!, {r4, pc}
_02031258:
	mov r0, r4
	bl _ZN8Graphics13FadeMainBlackEl
	ldmfd sp!, {r4, pc}
_02031264:
	mov r0, r4
	bl _ZN8Graphics13FadeMainBlackEl
	ldmfd sp!, {r4, pc}
_02031270:
	mov r0, r4
	bl _ZN8Graphics12FadeSubBlackEl
	ldmfd sp!, {r4, pc}
_0203127C:
	ldr r0, _020312C8 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _02031298
	bl _ZN9CUtilGame14isEventPlayingEv
	cmp r0, #0
	bne _020312A4
_02031298:
	mov r0, r4
	bl _ZN8Graphics16FadeScreensWhiteEl
	ldmfd sp!, {r4, pc}
_020312A4:
	mov r0, r4
	bl _ZN8Graphics13FadeMainWhiteEl
	ldmfd sp!, {r4, pc}
_020312B0:
	mov r0, r4
	bl _ZN8Graphics13FadeMainWhiteEl
	ldmfd sp!, {r4, pc}
_020312BC:
	mov r0, r4
	bl _ZN8Graphics12FadeSubWhiteEl
	ldmfd sp!, {r4, pc}
_020312C8: .word gUtilGame
	arm_func_end _ZN15CSceneDirection7fadeOutEii

	arm_func_start _ZN15CSceneDirection8isFadingEv
_ZN15CSceneDirection8isFadingEv: ; 0x020312CC
	ldr r12, _020312D4 ; =_ZN8Graphics17IsAnyScreenFadingEv
	bx r12
_020312D4: .word _ZN8Graphics17IsAnyScreenFadingEv
	arm_func_end _ZN15CSceneDirection8isFadingEv

	arm_func_start _ZN15CSceneDirection10loadSpriteEiPKcii
_ZN15CSceneDirection10loadSpriteEiPKcii: ; 0x020312D8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x54
	mov r10, r0
	mov r9, r1
	mov r5, #0x30
	mla r0, r9, r5, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	mov r8, r2
	mov r7, r3
	cmp r1, #0
	beq _02031354
	ldr r4, _02031534 ; =g3DPlaneCtrl
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	mla r0, r9, r5, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	mla r0, r9, r5, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r10, #0x3f0
	add r0, r0, #0x1000
	mla r0, r9, r5, r0
	mov r2, r5
	mov r1, #0
	bl MI_CpuFill8
_02031354:
	ldr r5, _02031534 ; =g3DPlaneCtrl
	add r1, r10, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x3e4]
	add r2, r9, #1
	mov r3, #0xa
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r1, r10, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0x3e4]
	add r2, r9, #1
	mov r3, #0xc8
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, r10, #0x1000
	ldr r1, [r0, #0x3e4]
	ldr r0, [r5]
	add r2, r9, #1
	mov r3, #0x1f
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
	ldr r0, [r5]
	add r1, r10, #0x1000
	ldr r1, [r1, #0x3e4]
	add r2, r9, #1
	ldr r3, _02031538 ; =0x00007FFF
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	mov r6, #0
	str r6, [sp]
	ldr r0, [r5]
	add r1, r10, #0x1000
	ldr r1, [r1, #0x3e4]
	add r2, r9, #1
	mov r3, r6
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	ldrb r0, [r8, #3]
	ldrb r4, [r8, #2]
	ldrb r3, [r8]
	ldrb r2, [r8, #1]
	ldr r1, _0203153C ; =0x6D62765F
	mov r2, r2, lsl #0x10
	orr r2, r2, r3, lsl #24
	orr r2, r2, r4, lsl #8
	orr r2, r0, r2
	cmp r2, r1
	beq _02031418
	ldr r0, _02031540 ; =0x7463765F
	mov r4, #0x30
	cmp r2, r0
	beq _0203145C
	b _02031498
_02031418:
	add r4, sp, #0x14
	ldr r1, _02031544 ; =0x0208FD04
	mov r0, r4
	mov r2, r8
	bl STD_TSPrintf
	ldr r1, _02031548 ; =0x0209A200
	ldr r0, [r5]
	ldr r2, [r1, #0x1c]
	mov r1, #1
	stmia sp, {r1, r6}
	mov r3, r4
	mov r1, #5
	str r6, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	mov r1, #0x30
	mla r1, r9, r1, r10
	b _020314D8
_0203145C:
	add r11, sp, #0x14
	ldr r1, _0203154C ; =0x0208FD0C
	mov r0, r11
	mov r2, r8
	bl STD_TSPrintf
	ldr r1, _02031548 ; =0x0209A200
	ldr r0, [r5]
	ldr r2, [r1, #0x20]
	mov r1, #1
	stmia sp, {r1, r6}
	mov r3, r11
	mov r1, #5
	str r6, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	b _020314D4
_02031498:
	add r11, sp, #0x14
	ldr r1, _02031550 ; =0x0208FD14
	mov r0, r11
	mov r2, r8
	bl STD_TSPrintf
	ldr r0, [r5]
	mov r2, r11
	str r6, [sp]
	str r6, [sp, #4]
	str r6, [sp, #8]
	str r6, [sp, #0xc]
	mov r1, #5
	mov r3, #1
	str r6, [sp, #0x10]
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
_020314D4:
	mla r1, r9, r4, r10
_020314D8:
	add r1, r1, #0x1000
	str r0, [r1, #0x3f0]
	mov r0, #0x30
	mul r4, r9, r0
	add r0, r10, r4
	add r0, r0, #0x1000
	mov r1, #1
	strb r1, [r0, #0x3f6]
	mov r3, #0
	strb r3, [r0, #0x3f4]
	strb r7, [r0, #0x3f5]
	str r3, [r0, #0x400]
	str r3, [r0, #0x404]
	add r1, r10, #0xf7
	ldr r2, [sp, #0x78]
	str r3, [r0, #0x3fc]
	str r2, [r0, #0x3f8]
	add r1, r1, #0x1300
	ldrsb r0, [r1, r4]
	orr r0, r0, #1
	strb r0, [r1, r4]
	add sp, sp, #0x54
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02031534: .word g3DPlaneCtrl
_02031538: .word 0x00007FFF
_0203153C: .word 0x6D62765F
_02031540: .word 0x7463765F
_02031544: .word unk_0208FD04
_02031548: .word gSceneArchives
_0203154C: .word unk_0208FD0C
_02031550: .word unk_0208FD14
	arm_func_end _ZN15CSceneDirection10loadSpriteEiPKcii

	arm_func_start _ZN15CSceneDirection10freeSpriteEi
_ZN15CSceneDirection10freeSpriteEi: ; 0x02031554
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	mov r7, r0
	mov r6, r1
	mov r5, #0x30
	mla r0, r6, r5, r7
	add r0, r0, #0x1000
	ldr r0, [r0, #0x3f0]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r4, _020315EC ; =g3DPlaneCtrl
	add r1, r7, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0x3e4]
	add r2, r6, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	mla r0, r6, r5, r7
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	mla r0, r6, r5, r7
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	mla r0, r6, r5, r7
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r7, #0x3f0
	add r0, r0, #0x1000
	mla r0, r6, r5, r0
	mov r2, r5
	mov r1, #0
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_020315EC: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection10freeSpriteEi

	arm_func_start _ZN15CSceneDirection15setSpriteAnchorEiii
_ZN15CSceneDirection15setSpriteAnchorEiii: ; 0x020315F0
	stmfd sp!, {r3, lr}
	mov lr, r1
	mov r1, #0x30
	mla r1, lr, r1, r0
	add r1, r1, #0x1000
	ldr r1, [r1, #0x3f0]
	mov r12, r2
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	and r1, r3, #0xff
	ldr r2, _0203163C ; =g3DPlaneCtrl
	str r1, [sp]
	add r1, r0, #0x1000
	ldr r0, [r2]
	ldr r1, [r1, #0x3e4]
	add r2, lr, #1
	and r3, r12, #0xff
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	ldmfd sp!, {r3, pc}
_0203163C: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection15setSpriteAnchorEiii

	arm_func_start _ZN15CSceneDirection10moveSpriteEiiiii
_ZN15CSceneDirection10moveSpriteEiiiii: ; 0x02031640
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r4, #0x30
	mul r7, r1, r4
	mov r8, r0
	add r0, r8, r7
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	cmp r1, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	ldr r1, [sp, #0x1c]
	mov r3, r3, lsl #0xc
	cmp r1, #0
	ldrne r1, [r0, #0x400]
	ldrne r0, [r0, #0x404]
	mov r2, r2, lsl #0xc
	addne r3, r3, r0
	ldr r6, [sp, #0x18]
	addne r2, r2, r1
	add r0, r8, r7
	cmp r6, #0
	addeq r0, r0, #0x1000
	streq r2, [r0, #0x400]
	streq r3, [r0, #0x404]
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	add r12, r0, #0x1000
	add r0, r8, #8
	add r1, r8, #0xc
	add r4, r1, #0x1400
	str r6, [r12, #0x3fc]
	add r5, r0, #0x1400
	str r2, [r5, r7]
	str r3, [r4, r7]
	ldr r2, [r5, r7]
	ldr r0, [r12, #0x400]
	mov r1, r6
	sub r0, r2, r0
	str r0, [r5, r7]
	ldr r2, [r4, r7]
	ldr r0, [r12, #0x404]
	sub r0, r2, r0
	str r0, [r4, r7]
	ldr r0, [r5, r7]
	bl _s32_div_f
	str r0, [r5, r7]
	ldr r0, [r4, r7]
	mov r1, r6
	bl _s32_div_f
	add r1, r8, #0xf7
	add r1, r1, #0x1300
	str r0, [r4, r7]
	ldrsb r0, [r1, r7]
	orr r0, r0, #0x10
	strb r0, [r1, r7]
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
	arm_func_end _ZN15CSceneDirection10moveSpriteEiiiii

	arm_func_start _ZN15CSceneDirection16moveSpriteToUnitEiiiiiii
_ZN15CSceneDirection16moveSpriteToUnitEiiiiiii: ; 0x02031718
	stmfd sp!, {r4, r5, lr}
	sub sp, sp, #0x1c
	cmp r2, #0
	mov r5, r0
	mov r4, r1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, pc}
	mov r1, r2
	mov r2, r3
	bl _ZN15CSceneDirection18findAdventureActorEii ; may be ov132 ; ov131(Mica)
	cmp r0, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, pc}
	ldr r2, _020317EC ; =g2DAdventureLogic
	ldr r1, [r0, #4]
	ldr r0, [r2]
	bl _ZN17C2DAdventureLogic12getActorByIdEi
	cmp r0, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r4, r5, pc}
	ldr lr, [r0, #0x84]
	ldr r2, [sp, #0x28]
	str lr, [sp, #0x10]
	ldr r12, [r0, #0x88]
	add lr, lr, r2
	str r12, [sp, #0x14]
	ldr r3, [r0, #0x8c]
	ldr r1, [sp, #0x2c]
	ldr r0, [sp, #0x30]
	add r12, r12, r1
	add r3, r3, r0
	add r0, sp, #0x10
	add r1, sp, #0xc
	add r2, sp, #8
	str lr, [sp, #0x10]
	str r12, [sp, #0x14]
	str r3, [sp, #0x18]
	bl NNS_G3dWorldPosToScrPos
	ldr r1, [sp, #0x34]
	mov r0, #0
	str r1, [sp]
	str r0, [sp, #4]
	ldr r2, [sp, #0xc]
	ldr r3, [sp, #8]
	mov r0, r5
	mov r1, r4
	bl _ZN15CSceneDirection10moveSpriteEiiiii
	add sp, sp, #0x1c
	ldmfd sp!, {r4, r5, pc}
_020317EC: .word g2DAdventureLogic
	arm_func_end _ZN15CSceneDirection16moveSpriteToUnitEiiiiiii

	arm_func_start _ZN15CSceneDirection14setSpriteScaleEiii
_ZN15CSceneDirection14setSpriteScaleEiii: ; 0x020317F0
	stmfd sp!, {r3, lr}
	mov r12, r1
	mov r1, #0x30
	mla r1, r12, r1, r0
	add r1, r1, #0x1000
	ldr r1, [r1, #0x3f0]
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	mov r1, r3, lsl #0x10
	mov r1, r1, asr #0x10
	ldr lr, _02031840 ; =g3DPlaneCtrl
	str r1, [sp]
	add r1, r0, #0x1000
	mov r3, r2, lsl #0x10
	ldr r0, [lr]
	ldr r1, [r1, #0x3e4]
	add r2, r12, #1
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	ldmfd sp!, {r3, pc}
_02031840: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection14setSpriteScaleEiii

	arm_func_start _ZN15CSceneDirection15fadeSpriteAlphaEilli
_ZN15CSceneDirection15fadeSpriteAlphaEilli: ; 0x02031844
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	mov r4, r1
	mov r6, #0x30
	mla r0, r4, r6, r5
	add r12, r0, #0x1000
	ldr r0, [r12, #0x3f0]
	cmp r0, #0
	ldmeqfd sp!, {r4, r5, r6, pc}
	ldr r1, [sp, #0x10]
	rsb r0, r2, r2, lsl #5
	str r0, [r12, #0x414]
	cmp r1, #0
	bne _020318A4
	ldr r2, [r12, #0x414]
	ldr r0, _020318E4 ; =g3DPlaneCtrl
	mov r3, r2, asr #0xc
	add r1, r5, #0x1000
	ldr r0, [r0]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
	ldmfd sp!, {r4, r5, r6, pc}
_020318A4:
	str r1, [r12, #0x410]
	rsb lr, r3, r3, lsl #5
	sub r0, r3, r2
	str lr, [r12, #0x41c]
	bl _s32_div_f
	mul r3, r4, r6
	add r2, r5, r3
	add r1, r5, #0xf7
	rsb r4, r0, r0, lsl #5
	add r0, r2, #0x1000
	str r4, [r0, #0x418]
	add r1, r1, #0x1300
	ldrsb r0, [r1, r3]
	orr r0, r0, #0x40
	strb r0, [r1, r3]
	ldmfd sp!, {r4, r5, r6, pc}
_020318E4: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection15fadeSpriteAlphaEilli

	arm_func_start _ZN15CSceneDirection14setSpriteDepthEii
_ZN15CSceneDirection14setSpriteDepthEii: ; 0x020318E8
	stmfd sp!, {r3, lr}
	mov lr, r1
	mov r1, #0x30
	mla r1, lr, r1, r0
	add r1, r1, #0x1000
	ldr r1, [r1, #0x3f0]
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	ldr r12, _0203192C ; =g3DPlaneCtrl
	add r1, r0, #0x1000
	mov r3, r2, lsl #0x10
	ldr r0, [r12]
	ldr r1, [r1, #0x3e4]
	add r2, lr, #1
	mov r3, r3, lsr #0x10
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldmfd sp!, {r3, pc}
_0203192C: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection14setSpriteDepthEii

	arm_func_start _ZN15CSceneDirection10showSpriteEii
_ZN15CSceneDirection10showSpriteEii: ; 0x02031930
	mov r3, #0x30
	mla r0, r1, r3, r0
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	cmp r1, #0
	strneb r2, [r0, #0x3f4]
	bx lr
	arm_func_end _ZN15CSceneDirection10showSpriteEii

	arm_func_start _ZN15CSceneDirection19setSpriteFullscreenEi
_ZN15CSceneDirection19setSpriteFullscreenEi: ; 0x0203194C
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	mov r5, r0
	mov r4, r1
	mov r0, #0x30
	mla r0, r4, r0, r5
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	cmp r1, #0
	addeq sp, sp, #4
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	mov r1, #0
	str r1, [r0, #0x400]
	str r1, [r0, #0x404]
	mov r3, #0x64
	ldr r6, _02031A04 ; =g3DPlaneCtrl
	str r3, [sp]
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	bl _ZN12C3DPlaneCtrl11setTexScaleEiiss
	mov r0, #1
	str r0, [sp]
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	mov r3, #8
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r1, r5, #0x1000
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	add r2, r4, #1
	mov r3, #0x12c
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r1, r5, #0x1000
	add r2, r4, #1
	mov r0, #0xc0
	str r0, [sp]
	ldr r0, [r6]
	ldr r1, [r1, #0x3e4]
	mov r3, #0x100
	bl _ZN12C3DPlaneCtrl8setTexWHEiiss
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_02031A04: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection19setSpriteFullscreenEi

	arm_func_start _ZN15CSceneDirection14getSpriteFlagsEi
_ZN15CSceneDirection14getSpriteFlagsEi: ; 0x02031A08
	mov r2, #0x30
	mla r2, r1, r2, r0
	add r0, r2, #0x1000
	ldr r0, [r0, #0x3f0]
	cmp r0, #0
	addne r0, r2, #0x1300
	ldrnesb r0, [r0, #0xf7]
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection14getSpriteFlagsEi

	arm_func_start FUN_02031a2c
FUN_02031a2c: ; 0x02031A2C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	mov r9, #0
	add r0, r10, #0x3f0
	mov r6, #0x30
	add r7, r0, #0x1000
	add r4, r10, #0x1000
	mov r8, #2
	mov r11, r9
	ldr r5, _02031ADC ; =g3DPlaneCtrl
	b _02031AD0
_02031A58:
	mla r0, r9, r6, r10
	add r0, r0, #0x1000
	ldr r0, [r0, #0x3f0]
	cmp r0, #0
	beq _02031ACC
	ldr r0, [r5]
	ldr r1, [r4, #0x3e4]
	add r2, r9, #1
	mov r3, r8
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	mla r0, r9, r6, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	mla r0, r9, r6, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	mla r0, r9, r6, r10
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	mla r0, r9, r6, r7
	mov r1, r11
	mov r2, r6
	bl MI_CpuFill8
_02031ACC:
	add r9, r9, #1
_02031AD0:
	cmp r9, #8
	blt _02031A58
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02031ADC: .word g3DPlaneCtrl
	arm_func_end FUN_02031a2c

	arm_func_start _ZN15CSceneDirection16selectSpriteCellEii
_ZN15CSceneDirection16selectSpriteCellEii: ; 0x02031AE0
	stmfd sp!, {r3, lr}
	mov r3, #0x30
	mla r3, r2, r3, r0
	add r2, r3, #0x1000
	ldr r12, [r2, #0x3f0]
	mov r2, r1
	add r1, r0, #0x1000
	ldr r3, _02031B18 ; =g3DPlaneCtrl
	ldr r1, [r1, #0x3e4]
	ldr r0, [r3]
	add r2, r2, #1
	and r3, r12, #0xff
	bl _ZN12C3DPlaneCtrl7setPlttEiih
	ldmfd sp!, {r3, pc}
_02031B18: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection16selectSpriteCellEii

	arm_func_start FUN_02031b1c
FUN_02031b1c: ; 0x02031B1C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r11, #0
	mov r6, r0
	ldr r10, _02031E64 ; =g3DPlaneCtrl
	mov r4, #0x30
	mov r5, r11
	b _02031E58
_02031B38:
	mla r2, r5, r4, r6
	add r0, r2, #0x1000
	ldr r1, [r0, #0x3f0]
	cmp r1, #0
	beq _02031E54
	add r0, r2, #0x1300
	ldrsb r0, [r0, #0xf6]
	cmp r0, #3
	addls pc, pc, r0, lsl #2
	b _02031E54
_02031B60: ; jump table
	b _02031E54 ; case 0
	b _02031B70 ; case 1
	b _02031BCC ; case 2
	b _02031C5C ; case 3
_02031B70:
	ldr r0, [r10]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	bne _02031E54
	mla r0, r5, r4, r6
	add r0, r0, #0x1000
	ldr r3, [r0, #0x3f8]
	ldr r1, [r0, #0x3f0]
	ldr r0, [r10]
	mov r2, #0
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r0, [r10]
	add r1, r6, #0x1000
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r6, #0xf6
	add r2, r0, #0x1300
	mul r1, r5, r4
	ldrsb r0, [r2, r1]
	add r0, r0, #1
	strb r0, [r2, r1]
_02031BCC:
	mla r0, r5, r4, r6
	add r0, r0, #0x1000
	ldr r1, [r0, #0x3f0]
	ldr r0, [r10]
	bl _ZN10C3DSprFile12isUploadDoneEi
	cmp r0, #0
	beq _02031E54
	mla r0, r5, r4, r6
	add r0, r0, #0x1000
	ldr r3, [r0, #0x3f0]
	add r1, r6, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	mla r1, r5, r4, r6
	str r11, [sp]
	add r1, r1, #0x1300
	ldrsb r3, [r1, #0xf5]
	add r1, r6, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	add r0, r6, #0xf7
	add r1, r6, #0xf6
	mul r2, r5, r4
	add r3, r0, #0x1300
	ldrsb r0, [r3, r2]
	add r1, r1, #0x1300
	orr r0, r0, #2
	strb r0, [r3, r2]
	ldrsb r0, [r1, r2]
	add r0, r0, #1
	strb r0, [r1, r2]
_02031C5C:
	mla r0, r5, r4, r6
	add r0, r0, #0x1300
	ldrsb r0, [r0, #0xf4]
	mov r3, #2
	cmp r0, #0
	beq _02031C94
	mov r0, #1
	str r0, [sp]
	add r1, r6, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	b _02031CA8
_02031C94:
	add r1, r6, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_02031CA8:
	mul r12, r5, r4
	add r0, r6, r12
	add r1, r0, #0x1300
	ldrsb r1, [r1, #0xf7]
	tst r1, #0x40
	beq _02031D74
	add r1, r6, #0x14
	add r3, r6, #0x410
	add r9, r1, #0x1400
	add r1, r0, #0x1000
	mov r2, #0
	add r3, r3, #0x1000
	add r0, r6, #0x1000
	b _02031D04
_02031CE0:
	ldr r8, [r9, r12]
	ldr r7, [r1, #0x418]
	add r7, r8, r7
	str r7, [r9, r12]
	ldr r7, [r3, r12]
	subs r7, r7, #1
	str r7, [r3, r12]
	beq _02031D10
	add r2, r2, #1
_02031D04:
	ldr r7, [r0, #0x3e0]
	cmp r2, r7
	blo _02031CE0
_02031D10:
	mov r2, #0x30
	mul r0, r5, r2
	add r1, r6, r0
	add r3, r1, #0x1000
	ldr r1, [r3, #0x410]
	ldr r7, _02031E64 ; =g3DPlaneCtrl
	cmp r1, #0
	bne _02031D4C
	add r1, r6, #0xf7
	add r8, r1, #0x1300
	ldrsb r1, [r8, r0]
	bic r1, r1, #0x40
	strb r1, [r8, r0]
	ldr r0, [r3, #0x41c]
	str r0, [r3, #0x414]
_02031D4C:
	mla r0, r5, r2, r6
	add r0, r0, #0x1000
	ldr r0, [r0, #0x414]
	add r1, r6, #0x1000
	mov r3, r0, asr #0xc
	ldr r0, [r7]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl8setAlphaEiih
_02031D74:
	mul r1, r5, r4
	add r3, r6, r1
	add r0, r3, #0x1300
	ldrsb r0, [r0, #0xf7]
	tst r0, #0x10
	beq _02031E1C
	add r7, r6, #4
	add r8, r6, #0x3fc
	add r12, r3, #0x1000
	mov r2, #0
	add r0, r6, #0x1400
	add r9, r7, #0x1400
	add lr, r8, #0x1000
	add r3, r6, #0x1000
	b _02031DE4
_02031DB0:
	ldr r8, [r0, r1]
	ldr r7, [r12, #0x408]
	add r7, r8, r7
	str r7, [r0, r1]
	ldr r8, [r9, r1]
	ldr r7, [r12, #0x40c]
	add r7, r8, r7
	str r7, [r9, r1]
	ldr r7, [lr, r1]
	subs r7, r7, #1
	str r7, [lr, r1]
	beq _02031DF0
	add r2, r2, #1
_02031DE4:
	ldr r7, [r3, #0x3e0]
	cmp r2, r7
	blo _02031DB0
_02031DF0:
	mov r0, #0x30
	mul r0, r5, r0
	add r1, r6, r0
	add r1, r1, #0x1000
	ldr r1, [r1, #0x3fc]
	cmp r1, #0
	addeq r1, r6, #0xf7
	addeq r2, r1, #0x1300
	ldreqsb r1, [r2, r0]
	biceq r1, r1, #0x10
	streqb r1, [r2, r0]
_02031E1C:
	mla r0, r5, r4, r6
	add r0, r0, #0x1000
	ldr r1, [r0, #0x404]
	ldr r2, [r0, #0x400]
	mov r0, r1, lsl #4
	mov r0, r0, asr #0x10
	str r0, [sp]
	mov r3, r2, lsl #4
	add r1, r6, #0x1000
	ldr r0, [r10]
	ldr r1, [r1, #0x3e4]
	add r2, r5, #1
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
_02031E54:
	add r5, r5, #1
_02031E58:
	cmp r5, #8
	blt _02031B38
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02031E64: .word g3DPlaneCtrl
	arm_func_end FUN_02031b1c

	arm_func_start _ZN15CSceneDirection17openMessageWindowEPciiiiiiiii
_ZN15CSceneDirection17openMessageWindowEPciiiiiiiii: ; 0x02031E68
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x28
	mov r5, r0
	ldr r0, [r5, #0x10]
	mov r6, #0
	mov r4, r1
	strb r6, [r5, #0x34]
	tst r0, #1
	bne _02031EA4
	orr r0, r0, #1
	str r0, [r5, #0x10]
	strb r6, [r5, #0x3f]
	strb r6, [r5, #0x3e]
	strb r6, [r5, #0x12e]
	strb r6, [r5, #0x20a]
_02031EA4:
	ldr r0, [sp, #0x48]
	cmp r2, #0
	strneb r2, [r5, #0x3c]
	cmp r3, #0
	strneb r3, [r5, #0x3d]
	cmp r0, #0
	strneb r0, [r5, #0x40]
	ldr r0, [sp, #0x4c]
	ldr r1, [sp, #0x58]
	cmp r0, #0
	strneb r0, [r5, #0x41]
	ldr r0, [sp, #0x50]
	cmp r0, #0
	strneb r0, [r5, #0x42]
	ldr r0, [sp, #0x54]
	cmp r0, #0
	strneb r0, [r5, #0x43]
	cmp r1, #0
	addne r0, r5, #0x1300
	strneh r1, [r0, #0x1a]
	ldr r1, [sp, #0x5c]
	cmp r1, #0
	addne r0, r5, #0x1300
	strneh r1, [r0, #0x1c]
	ldr r1, [sp, #0x60]
	cmp r1, #0
	addne r0, r5, #0x1000
	strne r1, [r0, #0x104]
	cmp r4, #0
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
	ldr r6, _02032034 ; =g3DPlaneCtrl
	ldrsh r1, [r5, #0x3a]
	mov r8, #0
	ldr r0, [r6]
	add r2, sp, #0x20
	add r3, sp, #0x24
	str r8, [sp, #0x20]
	bl _ZN10C3DSprFile14allocTexBufferEiPPvPm
	ldrsh r1, [r5, #0x3a]
	ldr r9, [sp, #0x20]
	ldr r0, [r6]
	bl _ZN12C3DPlaneCtrl11getTexWidthEi
	stmia sp, {r0, r8}
	mov r7, #1
	str r7, [sp, #8]
	str r7, [sp, #0xc]
	str r8, [sp, #0x10]
	str r8, [sp, #0x14]
	str r7, [sp, #0x18]
	ldr r0, _02032038 ; =gFont8
	str r8, [sp, #0x1c]
	ldr r0, [r0]
	mov r1, r4
	mov r2, r9
	mov r3, #0x40
	bl _ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE
	ldr r1, [sp, #0x24]
	mov r0, r9
	bl DC_FlushRange
	ldrsh r1, [r5, #0x3a]
	ldr r3, [sp, #0x24]
	ldr r0, [r6]
	mov r2, r9
	str r8, [sp]
	str r8, [sp, #4]
	str r8, [sp, #8]
	bl _ZN10C3DSprFile9uploadTexEiPvmhii
	str r8, [sp]
	ldrsh r1, [r5, #0x36]
	ldr r0, [r6]
	mov r3, r8
	mov r2, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsb r0, [r5, #0x3d]
	ldr r3, _0203203C ; =0x0208C364
	ldr r1, [r5, #0x48]
	sub r0, r0, #1
	add r0, r3, r0, lsl #2
	ldrsh r0, [r0, #2]
	ldr r12, [r5, #0x44]
	mov r2, r7
	add r0, r0, r1, asr #12
	add r0, r0, #7
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsb r4, [r5, #0x3d]
	ldrsh r1, [r5, #0x36]
	ldr r0, [r6]
	sub r4, r4, #1
	mov r4, r4, lsl #2
	ldrsh r3, [r3, r4]
	add r3, r3, r12, asr #12
	add r3, r3, #0xa
	mov r3, r3, lsl #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02032034: .word g3DPlaneCtrl
_02032038: .word gFont8
_0203203C: .word unk_0208C364
	arm_func_end _ZN15CSceneDirection17openMessageWindowEPciiiiiiiii

	arm_func_start _ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih
_ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih: ; 0x02032040
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r9, r1
	mov r10, r0
	mov r11, r2
	mov r8, r3
	cmp r9, #1
	ldr r7, [sp, #0x2c]
	beq _0203206C
	cmp r9, #2
	beq _02032078
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203206C:
	add r4, r10, #0x60
	mov r6, #6
	b _02032080
_02032078:
	add r4, r10, #0x13c
	mov r6, #0xa
_02032080:
	cmp r7, #0
	ldrsb r5, [r4, #0xd1]
	beq _020320C0
	mov r2, #0
	strb r7, [r4, #0xcf]
	strb r2, [r4, #0xcd]
	ldrsb r1, [r4, #0xcf]
	sub r0, r2, #1
	cmp r1, r0
	moveq r1, #1
	streqb r1, [r4, #0xcd]
	ldreqsb r0, [r10, #0x3d]
	moveq r11, r2
	cmpeq r0, r9
	subeq r0, r1, #2
	streqb r0, [r10, #0x3c]
_020320C0:
	ldr r0, [sp, #0x30]
	cmp r0, #0
	strneb r0, [r4, #0xd0]
	cmp r11, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, #0x60
	mla r0, r5, r0, r4
	mov r1, r11
	bl STD_CompareString
	cmp r0, #0
	bne _020321C0
	cmp r8, #0
	beq _020321C0
	mov r0, #0x60
	mla r0, r5, r0, r4
	mov r1, r8
	add r0, r0, #0x20
	bl STD_CompareString
	cmp r0, #0
	bne _020321C0
	cmp r7, #0
	beq _02032224
	mov r0, #0
	strb r7, [r4, #0xcf]
	strb r0, [r4, #0xcd]
	ldrsb r1, [r4, #0xcf]
	sub r0, r0, #1
	cmp r1, r0
	beq _02032148
	cmp r1, #1
	beq _02032164
	cmp r1, #2
	beq _020321A8
	b _02032224
_02032148:
	mov r1, #1
	strb r1, [r4, #0xcd]
	ldrsb r0, [r10, #0x3d]
	cmp r0, r9
	subeq r0, r1, #2
	streqb r0, [r10, #0x3c]
	b _02032224
_02032164:
	ldrsb r0, [r4, #0xd2]
	cmp r0, #0
	bne _02032224
	ldr r9, _020322B0 ; =g3DPlaneCtrl
	ldr r7, _020322B4 ; =0x00007FFF
_02032178:
	ldrsh r1, [r10, #0x36]
	ldr r0, [r9]
	mov r3, r7
	add r2, r6, r5, lsl #1
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	add r2, r6, #1
	ldrsh r1, [r10, #0x36]
	ldr r0, [r9]
	mov r3, r7
	add r2, r2, r5, lsl #1
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	b _02032224
_020321A8:
	ldrsb r0, [r4, #0xd2]
	cmp r0, #0
	bne _02032224
	ldr r9, _020322B0 ; =g3DPlaneCtrl
	ldr r7, _020322B8 ; =0x0000318C
	b _02032178
_020321C0:
	eor r1, r5, #1
	mov r6, #0x60
	mla r0, r1, r6, r4
	mov r1, r11
	bl STD_CompareString
	cmp r0, #0
	bne _0203220C
	cmp r8, #0
	beq _0203220C
	eor r0, r5, #1
	mla r2, r0, r6, r4
	mov r1, r8
	add r0, r2, #0x20
	bl STD_CompareString
	cmp r0, #0
	eoreq r0, r5, #1
	addeq r0, r0, #1
	streqb r0, [r4, #0xd2]
	beq _02032224
_0203220C:
	eor r1, r5, #1
	mla r0, r1, r6, r4
	mov r1, r11
	bl STD_CopyString
	sub r0, r6, #0x61
	strb r0, [r4, #0xd2]
_02032224:
	ldrb r0, [sp, #0x34]
	mov r6, #0x60
	strb r0, [r4, #0xcc]
	ldrsb r0, [r4, #0xd2]
	cmp r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r8, #0
	eor r0, r5, #1
	bne _02032280
	mla r3, r0, r6, r4
	mov r8, #0
	mov r7, #0x20
	mov r1, r8
	mov r2, r7
	add r0, r3, #0x20
	bl MI_CpuFill8
	eor r0, r5, #1
	mla r3, r0, r6, r4
	mov r1, r8
	mov r2, r7
	add r0, r3, #0x40
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02032280:
	mla r2, r0, r6, r4
	mov r1, r8
	add r0, r2, #0x20
	bl STD_CopyString
	ldr r1, [sp, #0x28]
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	eor r0, r5, #1
	mla r2, r0, r6, r4
	add r0, r2, #0x40
	bl STD_CopyString
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020322B0: .word g3DPlaneCtrl
_020322B4: .word 0x00007FFF
_020322B8: .word 0x0000318C
	arm_func_end _ZN15CSceneDirection10setSpeakerEiPKcS1_S1_iih

	arm_func_start _ZN15CSceneDirection15showYesNoChoiceEv
_ZN15CSceneDirection15showYesNoChoiceEv: ; 0x020322BC
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0xc
	mov r4, r0
	ldr r0, [r4, #0x10]
	ldr r3, [r4, #0x2c]
	orr r2, r0, #0x100
	add r0, r4, #0x1000
	mov r1, #2
	mov r7, #0
	strb r1, [r0, #0x324]
	str r3, [r0, #0x320]
	ldr r5, _02032380 ; =g3DPlaneCtrl
	str r2, [r4, #0x10]
	mov r6, #0xe
	strb r7, [r0, #0x325]
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r7, [sp]
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r2, r6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r3, #0x64
	str r3, [sp]
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r0, sp, #4
	str r0, [sp]
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r2, r6
	add r3, sp, #8
	bl _ZN12C3DPlaneCtrl13getDimensionsEiiPiS0_
	ldr r1, [sp, #8]
	add r0, r4, #0x1300
	strh r1, [r0, #0x26]
	ldrsb r1, [r0, #0x24]
	ldr r0, [sp, #4]
	bl _s32_div_f
	add r1, r4, #0x1300
	strh r0, [r1, #0x28]
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, pc}
_02032380: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection15showYesNoChoiceEv

	arm_func_start _ZN15CSceneDirection17showPictureChoiceEii
_ZN15CSceneDirection17showPictureChoiceEii: ; 0x02032384
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	mov r7, r0
	mov r6, r1
	mov r8, #0x30
	mla r0, r6, r8, r7
	add r0, r0, #0x1000
	ldr r4, _02032478 ; =g3DPlaneCtrl
	ldr r1, [r0, #0x3f0]
	ldr r0, [r4]
	mov r5, r2
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	addne sp, sp, #0xc
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, pc}
	mla r0, r6, r8, r7
	ldr r1, [r7, #0x10]
	add r0, r0, #0x1000
	orr r1, r1, #0x100
	str r1, [r7, #0x10]
	ldr r3, [r0, #0x3f0]
	add r0, r7, #0x1000
	mov r8, #0
	mov r6, #0xe
	str r3, [r0, #0x320]
	ldrsh r1, [r7, #0x36]
	strb r8, [r0, #0x325]
	strb r5, [r0, #0x324]
	ldr r0, [r4]
	mov r2, r6
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r8, [sp]
	ldrsh r1, [r7, #0x36]
	ldr r0, [r4]
	mov r2, r6
	mov r3, r8
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r3, #0x64
	str r3, [sp]
	ldrsh r1, [r7, #0x36]
	ldr r0, [r4]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	add r0, sp, #4
	str r0, [sp]
	ldrsh r1, [r7, #0x36]
	ldr r0, [r4]
	mov r2, r6
	add r3, sp, #8
	bl _ZN12C3DPlaneCtrl13getDimensionsEiiPiS0_
	ldr r1, [sp, #8]
	add r0, r7, #0x1300
	strh r1, [r0, #0x26]
	ldrsb r1, [r0, #0x24]
	ldr r0, [sp, #4]
	bl _s32_div_f
	add r1, r7, #0x1300
	strh r0, [r1, #0x28]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02032478: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection17showPictureChoiceEii

	arm_func_start _ZN15CSceneDirection15getChoiceCursorEv
_ZN15CSceneDirection15getChoiceCursorEv: ; 0x0203247C
	add r0, r0, #0x1300
	ldrsb r0, [r0, #0x25]
	bx lr
	arm_func_end _ZN15CSceneDirection15getChoiceCursorEv

	arm_func_start _ZN15CSceneDirection11holdMessageEv
_ZN15CSceneDirection11holdMessageEv: ; 0x02032488
	ldr r1, [r0, #0x10]
	orr r1, r1, #0x200
	str r1, [r0, #0x10]
	bx lr
	arm_func_end _ZN15CSceneDirection11holdMessageEv

	arm_func_start _ZN15CSceneDirection14setMessageTextEPKcPKvS3_
_ZN15CSceneDirection14setMessageTextEPKcPKvS3_: ; 0x02032498
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #4
	mov r4, r0
	add r12, r4, #0x1300
	ldrsh r5, [r12, #0x1c]
	mov r6, r3
	str r5, [sp]
	ldrsh r3, [r12, #0x1a]
	add r12, r4, #0x108
	mov r5, r2
	mov r2, r1
	add r1, r12, #0x1000
	bl FUN_0203257c
	add r1, r4, #0xb8
	mov r0, r5
	add r1, r1, #0x400
	mov r2, #0x40
	bl MI_CpuCopy8
	mov r0, r6
	add r1, r4, #0x218
	mov r2, #0x2a0
	bl MI_CpuCopy8
	add r0, r4, #0x1000
	mov r6, #2
	ldr r5, _02032578 ; =g3DPlaneCtrl
	ldr r1, [r0, #0xfc]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r3, r6
	mov r2, #3
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldrsb r0, [r4, #0x3f]
	cmp r0, #0
	movne r0, #0
	strneb r0, [r4, #0x3f]
	ldr r0, [r4, #0x10]
	tst r0, #1
	bne _02032558
	mov r1, #0
	orr r0, r1, #1
	str r0, [r4, #0x10]
	strb r1, [r4, #0x3f]
	strb r1, [r4, #0x3e]
	strb r1, [r4, #0x12e]
	strb r1, [r4, #0x20a]
_02032558:
	ldr r1, [r4, #0x10]
	add r0, r4, #0x1000
	orr r1, r1, #2
	mov r2, #1
	strb r2, [r0, #0x30d]
	str r1, [r4, #0x10]
	add sp, sp, #4
	ldmfd sp!, {r3, r4, r5, r6, pc}
_02032578: .word g3DPlaneCtrl
	arm_func_end _ZN15CSceneDirection14setMessageTextEPKcPKvS3_

	arm_func_start FUN_0203257c
FUN_0203257c: ; 0x0203257C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x200
	add r5, sp, #0
	mov r10, r1
	mov r0, r5
	mov r1, r2
	mov r9, r3
	ldr r8, [sp, #0x228]
	bl STD_CopyString
	ldrsb r0, [sp]
	mov r7, #0
	mov r6, r7
	cmp r0, #0
	beq _02032660
	mov r11, #0xc
	mov r4, r7
_020325BC:
	cmp r0, #0
	beq _0203263C
	cmp r0, #0xa
	beq _020325D8
	cmp r0, #0xc
	beq _020325EC
	b _020325F8
_020325D8:
	add r6, r6, #1
	mov r7, #0
	cmp r6, r8
	blt _0203263C
	strb r11, [r5]
_020325EC:
	mov r7, #0
	mov r6, r7
	b _0203263C
_020325F8:
	ldr r0, _0203266C ; =gFont12Manager
	mov r1, r5
	ldr r0, [r0]
	bl _ZN12CFontManager12getCharWidthEPc
	add r1, r7, r0
	cmp r1, r9
	blt _02032630
	add r6, r6, #1
	cmp r6, r8
	movge r1, #0xc
	movlt r1, #0xa
	mov r7, r4
	movge r6, r4
	strb r1, [r10], #1
_02032630:
	cmp r0, #0
	addne r0, r0, #1
	addne r7, r7, r0
_0203263C:
	ldrsb r0, [r5]
	tst r0, #0x80
	addne r5, r5, #1
	strneb r0, [r10], #1
	ldrsb r0, [r5]
	strb r0, [r10], #1
	ldrsb r0, [r5, #1]!
	cmp r0, #0
	bne _020325BC
_02032660:
	strb r0, [r10]
	add sp, sp, #0x200
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203266C: .word gFont12Manager
	arm_func_end FUN_0203257c

	arm_func_start _ZN15CSceneDirection17setTextInputFlagsEi
_ZN15CSceneDirection17setTextInputFlagsEi: ; 0x02032670
	add r2, r0, #0x1300
	ldrsb r2, [r2, #0xe]
	add r0, r0, #0x1000
	orr r1, r2, r1
	strb r1, [r0, #0x30e]
	bx lr
	arm_func_end _ZN15CSceneDirection17setTextInputFlagsEi

	arm_func_start _ZN15CSceneDirection19clearTextInputFlagsEi
_ZN15CSceneDirection19clearTextInputFlagsEi: ; 0x02032688
	add r2, r0, #0x1300
	ldrsb r2, [r2, #0xe]
	mvn r1, r1
	mov r1, r1, lsl #0x18
	and r1, r2, r1, asr #24
	add r0, r0, #0x1000
	strb r1, [r0, #0x30e]
	bx lr
	arm_func_end _ZN15CSceneDirection19clearTextInputFlagsEi

	arm_func_start _ZN15CSceneDirection11setTextWaitEi
_ZN15CSceneDirection11setTextWaitEi: ; 0x020326A8
	add r0, r0, #0x1000
	str r1, [r0, #0x104]
	bx lr
	arm_func_end _ZN15CSceneDirection11setTextWaitEi

	arm_func_start _ZN15CSceneDirection14setMessageOpenEi
_ZN15CSceneDirection14setMessageOpenEi: ; 0x020326B4
	cmp r1, #0
	ldr r1, [r0, #0x10]
	orrne r1, r1, #1
	biceq r1, r1, #1
	str r1, [r0, #0x10]
	bx lr
	arm_func_end _ZN15CSceneDirection14setMessageOpenEi

	arm_func_start _ZN15CSceneDirection14requestTextEndEi
_ZN15CSceneDirection14requestTextEndEi: ; 0x020326CC
	cmp r1, #4
	mov r1, #1
	strb r1, [r0, #0x3f]
	strneb r1, [r0, #0x34]
	bx lr
	arm_func_end _ZN15CSceneDirection14requestTextEndEi

	arm_func_start _ZN15CSceneDirection15getMessageFlagsEv
_ZN15CSceneDirection15getMessageFlagsEv: ; 0x020326E0
	ldr r0, [r0, #0x10]
	bx lr
	arm_func_end _ZN15CSceneDirection15getMessageFlagsEv

	arm_func_start FUN_020326e8
FUN_020326e8: ; 0x020326E8
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xc
	mov r5, #0
	mov r10, r0
	mov r9, r5
	ldr r4, _02032D28 ; =g3DPlaneCtrl
	b _02032720
_02032704:
	add r0, r10, r9, lsl #2
	ldr r1, [r0, #0x14]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r5
	bl _ZN10C3DSprFile10loadToVramEihi
	add r9, r9, #1
_02032720:
	cmp r9, #7
	blt _02032704
	mov r9, #0
	mov r1, r9
	add r0, r10, #0x34
	mov r2, #0x1e4
	bl MI_CpuFill8
	ldr r2, _02032D2C ; =0x00001108
	mov r1, r9
	add r0, r10, #0x218
	bl MI_CpuFill8
	ldr r4, _02032D28 ; =g3DPlaneCtrl
	mov r6, #1
	ldr r0, [r4]
	mov r1, #0xf
	mov r2, r6
	bl _ZN12C3DPlaneCtrl6createEib
	strh r0, [r10, #0x36]
	mov r1, #3
	ldr r0, [r4]
	mov r2, r1
	bl _ZN10C3DSprFile11createTex16Ehh
	add r1, r10, #0x1000
	strh r0, [r1, #0xfa]
	ldrsh r1, [r1, #0xfa]
	ldr r0, [r4]
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r0, [r4]
	mov r2, r6
	mov r1, #0x10
	bl _ZN12C3DPlaneCtrl6createEib
	add r2, r10, #0x1000
	strh r0, [r2, #0xf8]
	ldrsh r1, [r2, #0xf8]
	ldrsh r2, [r2, #0xfa]
	ldr r0, [r4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	add r1, r10, #0x1000
	ldrsh r1, [r1, #0xf8]
	ldr r0, [r4]
	mov r2, #0x36
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	add r6, r10, #0x1000
	b _02032800
_020327DC:
	mov r0, r9, lsl #0x13
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsh r1, [r6, #0xf8]
	ldr r0, [r4]
	mov r3, r5
	add r2, r9, #1
	bl _ZN12C3DPlaneCtrl8setTexSTEiiss
	add r9, r9, #1
_02032800:
	cmp r9, #8
	blt _020327DC
	add r0, r10, #0x1000
	ldr r4, _02032D28 ; =g3DPlaneCtrl
	mov r6, #0x40
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	mov r2, r6
	mov r3, #8
	bl _ZN12C3DPlaneCtrl11setTexWHAllEiss
	add r0, r10, #0x1000
	ldr r5, _02032D30 ; =0x00007FFF
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl15setColorMaskAllEit
	add r0, r10, #0x1000
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	mov r2, #0x32
	mov r3, #0x64
	bl _ZN12C3DPlaneCtrl15setPosAnchorAllEihh
	ldr r0, [r4]
	mov r8, #3
	mov r1, r8
	mov r7, #1
	mov r2, r7
	bl _ZN10C3DSprFile11createTex16Ehh
	strh r0, [r10, #0x3a]
	ldrsh r1, [r10, #0x3a]
	ldr r0, [r4]
	mov r9, #0
	mov r2, r9
	mov r3, r9
	bl _ZN10C3DSprFile10loadToVramEihi
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r7
	ldrsh r3, [r10, #0x3a]
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r7
	mov r3, r9
	bl _ZN12C3DPlaneCtrl8setTexSTEiiss
	mov r3, r6
	mov r6, #0x10
	str r6, [sp]
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl8setTexWHEiiss
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r7
	mov r3, #0x34
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r3, r5
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	ldr r3, [r10, #0x14]
	mov r5, #2
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	mov r3, #0x35
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r3, [r10, #0x18]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r8
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r8
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r8
	mov r3, #0x36
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r11, #4
	ldr r0, [r4]
	mov r1, r11
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6createEib
	strh r0, [r10, #0x38]
	ldr r3, [r10, #0x1c]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r7
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r7
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r7
	mov r3, #0x38
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	add r0, sp, #4
	str r0, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	add r3, sp, #8
	mov r2, r7
	bl _ZN12C3DPlaneCtrl13getDimensionsEiiPiS0_
	ldr r1, [r10, #0x1c]
	ldr r0, [r4]
	and r3, r1, #0xff
	ldrsh r1, [r10, #0x38]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r5
	mov r3, #0x38
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	str r7, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r3, r6
	mov r2, r5
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	str r9, [sp]
	ldr r3, [sp, #8]
	ldrsh r1, [r10, #0x38]
	mov r3, r3, lsl #0x10
	ldr r0, [r4]
	mov r2, r5
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r3, [r10, #0x1c]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r8
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r8
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r8
	mov r3, #0x38
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	str r7, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r8
	mov r3, #0x20
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [sp, #4]
	mov r2, r8
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r3, r9
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r3, [r10, #0x1c]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r11
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r9, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r11
	mov r3, r9
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r3, #0x38
	mov r2, r11
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	str r7, [sp]
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r11
	mov r3, #0x30
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [sp, #4]
	mov r2, r11
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldr r3, [sp, #8]
	ldrsh r1, [r10, #0x38]
	mov r3, r3, lsl #0x10
	ldr r0, [r4]
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r7, r5
	mov r6, r9
	mov r8, #0x39
	mov r5, #0x3a
	b _02032C00
_02032B9C:
	ldrsh r1, [r10, #0x36]
	mov r2, r9, lsl #1
	ldr r0, [r4]
	mov r3, r8
	add r2, r2, #6
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	mov r2, r9, lsl #1
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	add r2, r2, #6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r9, lsl #1
	add r2, r2, #7
	mov r3, r5
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r0, [r4]
	ldrsh r1, [r10, #0x36]
	mov r2, r9, lsl #1
	add r2, r2, #7
	mov r3, r7
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r9, r9, #1
_02032C00:
	cmp r9, #4
	blt _02032B9C
	ldr r4, _02032D28 ; =g3DPlaneCtrl
	ldr r3, [r10, #0x2c]
	mov r5, #0xe
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r6, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	mov r3, r6
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	mov r3, #0x33
	bl _ZN12C3DPlaneCtrl8setDepthEiij
	ldr r0, [r4]
	mov r1, #0x80
	mov r2, #1
	bl _ZN12C3DPlaneCtrl6createEib
	add r1, r10, #0x1000
	str r0, [r1, #0xfc]
	mov r5, #3
	ldr r0, [r4]
	mov r1, #5
	mov r2, r5
	bl _ZN10C3DSprFile11createTex16Ehh
	mov r1, r0
	add r0, r10, #0x1000
	str r1, [r0, #0x100]
	ldr r0, [r4]
	mov r2, r6
	mov r3, r6
	bl _ZN10C3DSprFile10loadToVramEihi
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	mov r2, #0x37
	bl _ZN12C3DPlaneCtrl11setDepthAllEij
	mov r1, #0xa
	add r0, r10, #0x1000
	str r1, [r0, #0x104]
	add r0, r10, #0x1300
	mov r1, #0x32
	strh r1, [r0, #0x14]
	mov r1, #0xf0
	strh r1, [r0, #0x1a]
	strh r5, [r0, #0x1c]
	mov r5, #2
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r10, #0x1000
	ldrsh r1, [r1, #0xf8]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add sp, sp, #0xc
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02032D28: .word g3DPlaneCtrl
_02032D2C: .word 0x00001108
_02032D30: .word 0x00007FFF
	arm_func_end FUN_020326e8

	arm_func_start FUN_02032d34
FUN_02032d34: ; 0x02032D34
	stmfd sp!, {r4, r5, r6, lr}
	mov r5, r0
	bl FUN_02032f3c
	ldr r4, _02032E2C ; =g3DPlaneCtrl
	ldrsh r1, [r5, #0x36]
	ldr r0, [r4]
	bl _ZN12C3DPlaneCtrl7destroyEi
	ldrsh r1, [r5, #0x38]
	ldr r0, [r4]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r0, r5, #0x1000
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	bl _ZN12C3DPlaneCtrl7destroyEi
	add r1, r5, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	bl _ZN12C3DPlaneCtrl7destroyEi
	mov r6, #0
	b _02032D98
_02032D84:
	add r0, r5, r6, lsl #2
	ldr r1, [r0, #0x14]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r6, r6, #1
_02032D98:
	cmp r6, #7
	blt _02032D84
	add r0, r5, #0x1000
	ldr r4, _02032E2C ; =g3DPlaneCtrl
	ldrsh r1, [r0, #0xfa]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, #0x1000
	ldrsh r1, [r0, #0xfa]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldrsh r1, [r0, #0xfa]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	ldrsh r1, [r5, #0x3a]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	ldrsh r1, [r5, #0x3a]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	ldrsh r1, [r5, #0x3a]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x100]
	ldr r0, [r4]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x100]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r5, #0x1000
	ldr r1, [r0, #0x100]
	ldr r0, [r4]
	bl _ZN10C3DSprFile7releaseEi
	ldmfd sp!, {r4, r5, r6, pc}
_02032E2C: .word g3DPlaneCtrl
	arm_func_end FUN_02032d34

	arm_func_start FUN_02032e30
FUN_02032e30: ; 0x02032E30
	stmfd sp!, {r4, lr}
	sub sp, sp, #0x10
	mov r4, r0
	ldr r2, [r4, #0x10]
	mov lr, #0
	mov r12, #1
	add r0, r4, #0x1000
	bic r2, r2, #4
	cmp r1, #0
	strb lr, [r0, #0x30d]
	strb lr, [r0, #0x30e]
	addeq sp, sp, #0x10
	str r2, [r4, #0x10]
	strb r12, [r4, #0x3c]
	strb r12, [r4, #0x3d]
	strb r12, [r4, #0x40]
	strb r12, [r4, #0x41]
	strb r12, [r4, #0x42]
	strb r12, [r4, #0x43]
	str lr, [r4, #0x54]
	str lr, [r4, #0x58]
	str lr, [r4, #0x5c]
	ldmeqfd sp!, {r4, pc}
	ldr r3, _02032F2C ; =gAllocator
	ldr r1, _02032F30 ; =0x0208FD34
	ldr r0, [r3]
	cmp r0, #0
	beq _02032EB8
	str lr, [sp]
	str lr, [sp, #4]
	str lr, [sp, #8]
	add r2, r4, #0x54
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_02032EB8:
	ldr r3, _02032F2C ; =gAllocator
	ldr r1, _02032F34 ; =0x0208FD4C
	ldr r0, [r3]
	cmp r0, #0
	beq _02032EEC
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	str r2, [sp, #8]
	mov r12, #1
	add r2, r4, #0x58
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
_02032EEC:
	ldr r3, _02032F2C ; =gAllocator
	ldr r1, _02032F38 ; =0x0208FD64
	ldr r0, [r3]
	cmp r0, #0
	addeq sp, sp, #0x10
	ldmeqfd sp!, {r4, pc}
	mov r2, #0
	str r2, [sp]
	str r2, [sp, #4]
	str r2, [sp, #8]
	mov r12, #1
	add r2, r4, #0x5c
	str r12, [sp, #0xc]
	bl _ZN7CFileIO10readDirectEPKcPPvP10CAllocatorlmih
	add sp, sp, #0x10
	ldmfd sp!, {r4, pc}
_02032F2C: .word gAllocator
_02032F30: .word unk_0208FD34
_02032F34: .word unk_0208FD4C
_02032F38: .word unk_0208FD64
	arm_func_end FUN_02032e30

	arm_func_start FUN_02032f3c
FUN_02032f3c: ; 0x02032F3C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
	mov r4, r0
	mov r8, #0
	mov r6, #2
	ldr r5, _02033140 ; =g3DPlaneCtrl
	str r8, [r4, #0x10]
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r2, r6
	mov r7, r8
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r3, r6
	mov r2, #3
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldrsh r1, [r4, #0x38]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	b _02032FC4
_02032F90:
	ldrsh r1, [r4, #0x36]
	mov r2, r8, lsl #1
	ldr r0, [r5]
	mov r3, r6
	add r2, r2, #6
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	mov r2, r8, lsl #1
	ldrsh r1, [r4, #0x36]
	ldr r0, [r5]
	mov r3, r6
	add r2, r2, #7
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r8, r8, #1
_02032FC4:
	cmp r8, #4
	blt _02032F90
	ldr r5, _02033140 ; =g3DPlaneCtrl
	add r1, r4, #0x1000
	mov r6, #2
	ldr r0, [r5]
	ldr r1, [r1, #0xfc]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r4, #0x1000
	ldr r0, [r5]
	ldr r1, [r1, #0xfc]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0x1000
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r4, #0x1000
	ldrsh r1, [r1, #0xf8]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	mov r8, #0
	ldr r5, _02033144 ; =gAllocator
	b _02033054
_02033030:
	add r0, r4, r8, lsl #2
	ldr r1, [r0, #0x54]
	cmp r1, #0
	beq _02033048
	mov r0, r5
	bl _ZN10CAllocator10deallocateEPv
_02033048:
	add r0, r4, r8, lsl #2
	str r7, [r0, #0x54]
	add r8, r8, #1
_02033054:
	cmp r8, #3
	blt _02033030
	mov r8, #0
	b _02033110
_02033064:
	mov r0, #6
	mla r6, r8, r0, r4
	mov r9, #0
	ldr r5, _02033140 ; =g3DPlaneCtrl
	b _02033104
_02033078:
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0x20]
	cmp r1, #0
	beq _020330BC
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0x20]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0x20]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
_020330BC:
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0xfc]
	cmp r1, #0
	beq _02033100
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0xfc]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r6, r9, lsl #1
	add r0, r0, #0x100
	ldrsh r1, [r0, #0xfc]
	ldr r0, [r5]
	bl _ZN10C3DSprFile7releaseEi
_02033100:
	add r9, r9, #1
_02033104:
	cmp r9, #3
	blt _02033078
	add r8, r8, #1
_02033110:
	cmp r8, #2
	blt _02033064
	mov r5, #0xdc
	mov r1, r7
	mov r2, r5
	add r0, r4, #0x60
	bl MI_CpuFill8
	mov r1, r7
	mov r2, r5
	add r0, r4, #0x13c
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
_02033140: .word g3DPlaneCtrl
_02033144: .word gAllocator
	arm_func_end FUN_02032f3c

	arm_func_start FUN_02033148
FUN_02033148: ; 0x02033148
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #8
	mov r10, r0
	ldrsb r0, [r10, #0x34]
	mov r11, r1
	mov r5, #2
	cmp r0, #0
	ldr r4, _02033984 ; =g3DPlaneCtrl
	mov r8, #1
	beq _02033190
	ldr r0, [r10, #0x10]
	tst r0, #0x80
	beq _02033190
	tst r0, #0x20
	beq _02033190
	tst r0, #2
	biceq r0, r0, #1
	streq r0, [r10, #0x10]
_02033190:
	ldr r0, [r10, #0x10]
	ldrsh r1, [r10, #0x36]
	tst r0, #1
	ldr r0, [r4]
	mov r2, r5
	bne _020331EC
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	ldrsh r1, [r10, #0x38]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r10, #0x1000
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	mov r2, r5
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020331EC:
	mov r3, r8
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r1, r10, #0x1000
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	mov r2, r5
	mov r3, r8
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	ldr r1, [r10, #0x10]
	mov r0, r10
	bic r2, r1, #0xc0
	add r1, r10, #0x34
	str r2, [r10, #0x10]
	bl FUN_02034304
	cmp r0, #0
	ldrne r0, [r10, #0x10]
	orrne r0, r0, #0x40
	strne r0, [r10, #0x10]
	bne _0203324C
	ldrsb r0, [r10, #0x3f]
	cmp r0, #0
	ldrne r0, [r10, #0x10]
	orrne r0, r0, #0x80
	strne r0, [r10, #0x10]
_0203324C:
	ldr r0, [r10, #0x10]
	mov r7, #0
	tst r0, #0xc0
	addne r0, r10, #0x1000
	mov r9, #2
	ldr r4, _02033984 ; =g3DPlaneCtrl
	strneb r8, [r0, #0x30c]
	bne _02033280
	ldrsb r0, [r10, #0x34]
	cmp r0, #0
	add r0, r10, #0x1000
	strneb r8, [r0, #0x30c]
	streqb r7, [r0, #0x30c]
_02033280:
	ldrsb r0, [r10, #0x3c]
	ldr r2, [r10, #0x44]
	ldr r1, [r10, #0x48]
	cmp r0, #0
	mov r5, r2, asr #0xc
	mov r6, r1, asr #0xc
	ble _020333B8
	ldrsb r0, [r10, #0x34]
	cmp r0, #0
	bne _020333B8
	add r0, r10, #0x100
	ldrsb r0, [r0, #0x2f]
	cmp r0, #0
	addle r0, r10, #0x200
	ldrlesb r0, [r0, #0xb]
	cmple r0, #0
	ble _020333B8
	str r8, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r8
	mov r3, r9
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	str r8, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r9
	mov r3, r9
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	str r7, [sp]
	ldrsb r3, [r10, #0x3c]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r9
	sub r3, r3, #1
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	ldrsb r0, [r10, #0x3d]
	ldr r7, _02033988 ; =0x0208C364
	mov r2, r9
	sub r0, r0, #1
	add r0, r7, r0, lsl #2
	ldrsh r0, [r0, #2]
	add r0, r6, r0
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsb r3, [r10, #0x3d]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	sub r3, r3, #1
	mov r3, r3, lsl #2
	ldrsh r3, [r7, r3]
	add r3, r5, r3
	mov r3, r3, lsl #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldrsb r0, [r10, #0x3d]
	mov r2, r8
	sub r0, r0, #1
	add r0, r7, r0, lsl #2
	ldrsh r0, [r0, #2]
	add r0, r6, r0
	add r0, r0, #7
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsb r3, [r10, #0x3d]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	sub r3, r3, #1
	mov r3, r3, lsl #2
	ldrsh r3, [r7, r3]
	add r3, r5, r3
	add r3, r3, #0xa
	mov r3, r3, lsl #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	b _020333E0
_020333B8:
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r3, r9
	mov r2, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, r9
	mov r3, r9
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_020333E0:
	ldr r0, [r10, #0x10]
	mov r1, #0
	tst r0, #4
	ldr r4, _02033984 ; =g3DPlaneCtrl
	beq _02033404
	add r0, r10, #0x1300
	ldrsb r0, [r0, #0xe]
	tst r0, #0x20
	strne r1, [r10, #0x30]
_02033404:
	ldr r0, [r10, #0x10]
	tst r0, #0x40
	addeq r0, r10, #0x1300
	ldreqsb r0, [r0, #0xd]
	cmpeq r0, #4
	bne _0203348C
	ldr r0, [r10, #0x30]
	cmp r0, #0
	beq _02033444
	mov r0, #1
	str r0, [sp]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, #3
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_02033444:
	ldr r0, [r10, #0x30]
	and r0, r0, #0x1f
	mov r0, r0, asr #1
	rsb r1, r0, #0x1f
	orr r0, r1, r1, lsl #5
	orr r0, r0, r1, lsl #10
	mov r2, r0, lsl #0x10
	mov r3, r2, lsr #0x10
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, #3
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	add r0, r10, #0x1000
	ldr r1, [r10, #0x30]
	ldr r0, [r0, #0x3e0]
	add r0, r1, r0
	str r0, [r10, #0x30]
	b _020334A4
_0203348C:
	str r1, [r10, #0x30]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r4]
	mov r2, #3
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_020334A4:
	ldrsb r1, [r10, #0x42]
	ldr r3, _0203398C ; =0x0208C36C
	ldr r0, _02033984 ; =g3DPlaneCtrl
	sub r1, r1, #1
	add r1, r3, r1, lsl #2
	ldrsh r1, [r1, #2]
	mov r2, #3
	str r1, [sp]
	ldrsb r4, [r10, #0x42]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r0]
	sub r4, r4, #1
	mov r4, r4, lsl #2
	ldrsh r3, [r3, r4]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldrsb r0, [r10, #0x34]
	ldrsh r2, [r10, #0x36]
	mov r3, #1
	cmp r0, #0
	movne r0, #1
	strneb r0, [r10, #0x12d]
	strneb r0, [r10, #0x209]
	ldr r0, [r10, #0x10]
	add r1, r10, #0x60
	bic r4, r0, #0x30
	mov r0, r10
	str r4, [r10, #0x10]
	bl FUN_02034784
	mov r3, #1
	orr r4, r0, #0
	ldrsh r2, [r10, #0x36]
	mov r0, r10
	add r1, r10, #0x13c
	sub r3, r3, #2
	bl FUN_02034784
	orrs r0, r4, r0
	ldrne r0, [r10, #0x10]
	orrne r0, r0, #0x10
	strne r0, [r10, #0x10]
	bne _02033558
	ldrsb r0, [r10, #0x34]
	cmp r0, #0
	ldrne r0, [r10, #0x10]
	orrne r0, r0, #0x20
	strne r0, [r10, #0x10]
_02033558:
	ldr r2, [r10, #0x10]
	ldr r1, _02033990 ; =0x020A0640
	tst r2, #0x100
	ldr r0, _02033984 ; =g3DPlaneCtrl
	beq _02033878
	tst r2, #4
	beq _02033878
	tst r2, #2
	beq _02033878
	ldrb r0, [r1, #0x507]
	mov r3, #0x80
	mov r4, #0x40
	cmp r0, #1
	ldrb r0, [r1, #0x507]
	movne r3, #2
	cmp r0, #1
	add r0, r10, #0x4200
	ldrh r2, [r0, #0x5c]
	movne r4, #0x400
	orr r0, r4, r3
	tst r2, r0
	beq _0203363C
	ldrb r0, [r1, #0x507]
	mov r2, #0x40
	cmp r0, #1
	add r0, r10, #0x4200
	ldrh r0, [r0, #0x5c]
	movne r2, #0x400
	tst r0, r2
	addne r0, r10, #0x1300
	ldrnesb r2, [r0, #0x25]
	addne r0, r10, #0x1000
	subne r2, r2, #1
	strneb r2, [r0, #0x325]
	ldrb r0, [r1, #0x507]
	mov r1, #0x80
	cmp r0, #1
	add r0, r10, #0x4200
	ldrh r0, [r0, #0x5c]
	movne r1, #2
	tst r0, r1
	addne r0, r10, #0x1300
	ldrnesb r1, [r0, #0x25]
	addne r0, r10, #0x1000
	addne r1, r1, #1
	strneb r1, [r0, #0x325]
	add r0, r10, #0x1300
	ldrsb r2, [r0, #0x25]
	ldrsb r1, [r0, #0x24]
	add r0, r2, r1
	bl _s32_div_f
	add r0, r10, #0x1000
	strb r1, [r0, #0x325]
	ldr r0, _02033994 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
	b _020336E4
_0203363C:
	add r0, r10, #0x4000
	ldr r0, [r0, #0x27c]
	cmp r0, #0
	beq _020336E4
	add r4, r10, #0x1300
	ldrh r1, [r4, #0x28]
	ldrsb r0, [r4, #0x24]
	ldrh r2, [r4, #0x26]
	mov r9, #0
	mul r0, r1, r0
	rsb r7, r2, #0xf8
	rsb r8, r0, #0x80
	b _020336D8
_02033670:
	ldrh r2, [r4, #0x26]
	mov r0, r10
	mov r1, #1
	add r2, r7, r2
	str r2, [sp]
	ldrh r11, [r4, #0x28]
	mov r2, r7
	mov r3, r8
	add r11, r8, r11
	str r11, [sp, #4]
	bl FUN_02030114
	cmp r0, #0
	beq _020336CC
	add r0, r10, #0x1300
	ldrsb r0, [r0, #0x25]
	cmp r0, r9
	beq _020336C0
	ldr r0, _02033994 ; =gAudioPlayer
	mov r1, #8
	bl _ZN11AudioPlayer10playEffectEi
_020336C0:
	add r0, r10, #0x1000
	strb r9, [r0, #0x325]
	b _020336E4
_020336CC:
	ldrh r0, [r4, #0x28]
	add r9, r9, #1
	add r8, r8, r0
_020336D8:
	ldrsb r0, [r4, #0x24]
	cmp r9, r0
	blt _02033670
_020336E4:
	mov r0, #0x80
	str r0, [sp]
	ldr r7, _02033984 ; =g3DPlaneCtrl
	mov r4, #0xe
	ldrsh r1, [r10, #0x36]
	ldr r0, [r7]
	mov r2, r4
	mov r3, #0xf8
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r11, #0
	str r11, [sp]
	add r0, r10, #0x1300
	ldrsh r1, [r10, #0x36]
	ldrsb r3, [r0, #0x25]
	ldr r0, [r7]
	mov r2, r4
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	mov r2, r4
	mov r4, #1
	str r4, [sp]
	ldr r0, [r7]
	ldrsh r1, [r10, #0x36]
	mov r8, #2
	mov r3, r8
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	ldr r0, [r7]
	mov r3, r8
	ldrsh r1, [r10, #0x36]
	mov r2, #3
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r0, r10, #0x4000
	ldr r0, [r0, #0x280]
	cmp r0, #0
	beq _020337EC
	add r4, r10, #0x1300
	ldrh r1, [r4, #0x28]
	ldrsb r0, [r4, #0x24]
	ldrh r2, [r4, #0x26]
	mov r9, r11
	mul r0, r1, r0
	rsb r7, r2, #0xf8
	rsb r8, r0, #0x80
	b _020337DC
_02033790:
	ldrh r2, [r4, #0x26]
	mov r0, r10
	mov r1, #4
	add r2, r7, r2
	str r2, [sp]
	ldrh r12, [r4, #0x28]
	mov r2, r7
	mov r3, r8
	add r12, r8, r12
	str r12, [sp, #4]
	bl FUN_02030114
	cmp r0, #0
	addne r0, r10, #0x1000
	strneb r9, [r0, #0x325]
	movne r11, #1
	bne _0203383C
	ldrh r0, [r4, #0x28]
	add r9, r9, #1
	add r8, r8, r0
_020337DC:
	ldrsb r0, [r4, #0x24]
	cmp r9, r0
	blt _02033790
	b _0203383C
_020337EC:
	ldr r1, _02033990 ; =0x020A0640
	ldrb r0, [r1, #0x507]
	cmp r0, #1
	add r0, r10, #0x4200
	ldrh r0, [r0, #0x5c]
	movne r4, #0x10
	tst r0, r4
	movne r11, #1
	bne _0203383C
	ldrb r0, [r1, #0x507]
	mov r1, #2
	cmp r0, #1
	add r0, r10, #0x4200
	ldrh r0, [r0, #0x5c]
	movne r1, #0x80
	tst r0, r1
	movne r11, #1
	subne r1, r11, #2
	addne r0, r10, #0x1000
	strneb r1, [r0, #0x325]
_0203383C:
	cmp r11, #0
	ldr r0, _02033984 ; =g3DPlaneCtrl
	beq _0203388C
	ldr r1, [r10, #0x10]
	mov r2, #0xe
	bic r1, r1, #0x100
	str r1, [r10, #0x10]
	ldrsh r1, [r10, #0x36]
	ldr r0, [r0]
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, _02033994 ; =gAudioPlayer
	mov r1, #1
	bl _ZN11AudioPlayer10playEffectEi
	b _0203388C
_02033878:
	ldrsh r1, [r10, #0x36]
	ldr r0, [r0]
	mov r2, #0xe
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_0203388C:
	ldr r4, _02033984 ; =g3DPlaneCtrl
	add r1, r10, #0x1000
	add r2, r5, #0xc
	add r0, r6, #0x12
	mov r2, r2, lsl #0x10
	mov r3, r0, lsl #0x10
	ldr r0, [r4]
	ldr r1, [r1, #0xfc]
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
	add r0, r10, #0x1000
	add r2, r5, #0xc
	add r1, r6, #0x12
	mov r2, r2, lsl #0x10
	mov r3, r1, lsl #0x10
	ldrsh r1, [r0, #0xf8]
	ldr r0, [r4]
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldr r0, [r10, #0x10]
	tst r0, #0x50
	bne _02033904
	tst r0, #2
	beq _02033904
	mov r0, r10
	mov r2, r11
	add r1, r10, #0x218
	bl FUN_02033998
_02033904:
	ldr r0, [r10, #0x10]
	tst r0, #0x200
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	add r0, r10, #0x4200
	ldrh r0, [r0, #0x5c]
	cmp r0, #0
	bne _02033938
	add r0, r10, #0x4000
	ldr r0, [r0, #0x27c]
	cmp r0, #0
	addeq sp, sp, #8
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02033938:
	add r2, r10, #0x1300
	add r1, r10, #0x4200
	add r0, r10, #0x4000
	ldr r3, [r0, #0x27c]
	ldrh r4, [r2, #0x2a]
	ldrh r1, [r1, #0x5c]
	add r0, r10, #0x2a
	cmp r3, #0
	add r3, r0, #0x1300
	orr r0, r4, r1
	strh r0, [r2, #0x2a]
	ldrneh r0, [r3]
	orrne r0, r0, #0x4000
	strneh r0, [r3]
	ldr r0, [r10, #0x10]
	bic r0, r0, #0x200
	str r0, [r10, #0x10]
	add sp, sp, #8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02033984: .word g3DPlaneCtrl
_02033988: .word unk_0208C364
_0203398C: .word unk_0208C36C
_02033990: .word gGameData
_02033994: .word gAudioPlayer
	arm_func_end FUN_02033148

	arm_func_start FUN_02033998
FUN_02033998: ; 0x02033998
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xb4
	mov r4, r1
	add r1, r4, #0x1000
	ldrsb r1, [r1, #0xf4]
	mov r8, r0
	mov r7, r2
	cmp r1, #0
	mov r6, #2
	mov r9, #1
	mov r10, #0
	ldr r5, _020342E4 ; =g3DPlaneCtrl
	beq _020339F0
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe0]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
_020339F0:
	add r1, r4, #0x1000
	ldrsb r2, [r1, #0xf5]
	mov r0, #0
	str r0, [sp, #0x20]
	cmp r2, #6
	addls pc, pc, r2, lsl #2
	b _020342D8
_02033A0C: ; jump table
	b _02033A28 ; case 0
	b _02033A34 ; case 1
	b _02033A90 ; case 2
	b _02033DFC ; case 3
	b _02034158 ; case 4
	b _02034228 ; case 5
	b _020342D0 ; case 6
_02033A28:
	add sp, sp, #0xb4
	mov r0, #1
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02033A34:
	mov r6, #2
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe0]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	add r1, r4, #0x1000
	ldrsb r2, [r1, #0xf5]
	add r5, r4, #0xef0
	ldr r3, _020342E8 ; =0x00007FFF
	add r0, r4, #0x1100
	strh r3, [r0, #6]
	ldr r0, [sp, #0x20]
	add r2, r2, #1
	str r5, [r1, #0xf0]
	strb r0, [r1, #0xf7]
	strh r0, [r1, #0xfa]
	strb r2, [r1, #0xf5]
	b _020342D8
_02033A90:
	mov r9, r0
	strb r0, [r1, #0xf8]
	add r0, r4, #0xf8
	ldr r8, [r1, #0xf0]
	mov r6, #1
	add r1, r0, #0x1000
	b _02033AEC
_02033AAC:
	ldrsb r0, [r8]
	cmp r0, #0xa
	cmpne r0, #0xc
	beq _02033AD8
	ldrsb r0, [r1]
	add r0, r0, #1
	strb r0, [r1]
	ldrsb r0, [r8]
	tst r0, #0x80
	addne r8, r8, #1
	addne r9, r9, #1
_02033AD8:
	ldrsb r0, [r8]
	cmp r0, #0xc
	beq _02033AF8
	add r9, r9, #1
	add r8, r8, #1
_02033AEC:
	ldrsb r0, [r8]
	cmp r0, #0
	bne _02033AAC
_02033AF8:
	add r0, r4, #0x1000
	add r7, sp, #0x30
	ldr r1, [r0, #0xf0]
	mov r0, r7
	add r2, r9, #1
	bl STD_CopyLString
	add r0, r9, #2
	strb r10, [r7, r0]
	ldrsb r0, [r8]
	ldr r7, _020342EC ; =gFont12Manager
	mov r2, #3
	cmp r0, #0
	addne r1, r8, #1
	addne r0, r4, #0x1000
	strne r1, [r0, #0xf0]
	addeq r0, r4, #0x1000
	streq r10, [r0, #0xf0]
	ldr r0, [r7]
	mov r1, r6
	bl _ZN12CFontManager10setSpacingEii
	ldr r1, [r4, #0xee8]
	mov r9, #0
	ldr r0, [r5]
	add r2, sp, #0x28
	add r3, sp, #0x2c
	str r9, [sp, #0x28]
	bl _ZN10C3DSprFile14allocTexBufferEiPPvPm
	ldr r10, [sp, #0x28]
	mov r0, #0x40
	stmia sp, {r0, r9}
	str r9, [sp, #8]
	str r6, [sp, #0xc]
	add r0, r4, #0x2e0
	str r0, [sp, #0x10]
	mov r0, #0x180
	str r0, [sp, #0x14]
	str r9, [sp, #0x18]
	str r9, [sp, #0x1c]
	ldr r0, [r7]
	add r1, sp, #0x30
	mov r2, r10
	mov r3, #0x100
	bl _ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE
	ldr r1, [sp, #0x2c]
	mov r0, r10
	bl DC_FlushRange
	ldr r3, [sp, #0x2c]
	ldr r1, [r4, #0xee8]
	ldr r0, [r5]
	mov r2, r10
	str r9, [sp]
	str r9, [sp, #4]
	str r9, [sp, #8]
	bl _ZN10C3DSprFile9uploadTexEiPvmhii
	ldr r0, [r7]
	mov r1, r6
	mov r2, r6
	bl _ZN12CFontManager10setSpacingEii
	add r0, r4, #0x1100
	strh r9, [r0]
	add r0, r4, #0x1000
	ldr r2, [r4, #0xee8]
	strh r9, [r0, #0xfe]
	strb r9, [r0, #0xf9]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r7, #2
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r2, r7
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0x1000
	ldrsb r3, [r0, #0xf8]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	add r2, r4, #0x2e0
	bl _ZN12C3DPlaneCtrl9setBoundsEiP12SGlyphBoundsi
	str r6, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r2, r6
	mov r3, r7
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r8, r4, #0x1000
	mov r7, r9
	mov r10, #0x8a
	ldr r6, _020342F0 ; =0x51EB851F
	b _02033CA0
_02033C60:
	add r0, r4, r9, lsl #3
	add r3, r0, #0x200
	ldrsh r0, [r3, #0xe2]
	add r2, r9, #1
	smulbb r1, r0, r10
	mov r0, r1, lsr #0x1f
	smull r1, r11, r6, r1
	add r11, r0, r11, asr #5
	mov r0, r11, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	ldrsh r3, [r3, #0xe0]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_02033CA0:
	ldrsb r0, [r8, #0xf8]
	cmp r9, r0
	blt _02033C60
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe0]
	ldr r0, _020342E4 ; =g3DPlaneCtrl
	mov r5, #2
	ldr r0, [r0]
	mov r2, r5
	mov r3, #1
	mov r8, #0
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe0]
	ldr r0, _020342E4 ; =g3DPlaneCtrl
	mov r2, r5
	ldr r0, [r0]
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe2]
	ldr r0, _020342E4 ; =g3DPlaneCtrl
	add r2, sp, #0x24
	ldr r0, [r0]
	str r8, [sp, #0x24]
	add r3, sp, #0x2c
	bl _ZN10C3DSprFile14allocTexBufferEiPPvPm
	mov r9, r8
	ldr r10, [sp, #0x24]
	add r5, r4, #0x1000
	mov r11, #0x40
	ldr r6, _020342F4 ; =gRubi8Manager
	b _02033DB8
_02033D20:
	mov r0, #0x2a
	mul r0, r9, r0
	add r3, r4, r0
	strb r7, [r3, #3]
	ldrsh r2, [r4, r0]
	ldrsh r1, [r5, #0xfa]
	cmp r2, r1
	blt _02033DB4
	ldrsb r0, [r5, #0xf8]
	add r0, r1, r0
	cmp r2, r0
	bgt _02033DB4
	str r11, [sp]
	str r7, [sp, #4]
	mov r0, r8, lsl #3
	str r0, [sp, #8]
	mov r0, #9
	str r0, [sp, #0xc]
	str r7, [sp, #0x10]
	str r7, [sp, #0x14]
	str r7, [sp, #0x18]
	str r7, [sp, #0x1c]
	add r1, r3, #0xa
	ldr r0, [r6]
	mov r2, r10
	mov r3, r11
	bl _ZN12CFontManager15drawTextTex4bppEPcPviiiiiPNS_11GlyphBoundsEiiNS_9AlignmentE
	mov r1, #0x2a
	mla r1, r9, r1, r4
	ldr r0, [r6]
	add r1, r1, #0xa
	add r8, r8, #1
	bl _ZN12CFontManager12getTextWidthEPc
	mov r1, #0x2a
	mla r1, r9, r1, r4
	strb r0, [r1, #4]
	strb r8, [r1, #3]
_02033DB4:
	add r9, r9, #1
_02033DB8:
	cmp r9, #0x10
	blt _02033D20
	ldr r1, [sp, #0x2c]
	mov r0, r10
	bl DC_FlushRange
	add r0, r4, #0xe00
	ldr r2, _020342E4 ; =g3DPlaneCtrl
	ldrsh r1, [r0, #0xe2]
	ldr r3, [sp, #0x2c]
	ldr r0, [r2]
	mov r5, #0
	str r5, [sp]
	str r5, [sp, #4]
	mov r2, r10
	str r5, [sp, #8]
	bl _ZN10C3DSprFile9uploadTexEiPvmhii
	b _02034144
_02033DFC:
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r2, #2
	mov r3, #1
	mov r10, #0x2a
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r1, r4, #0x1000
	add r0, r8, #0x1000
	ldrsh r2, [r1, #0xfc]
	ldr r0, [r0, #0x3e0]
	ldrsh r3, [r1, #0xfe]
	mul r0, r2, r0
	mov r0, r0, lsl #0x10
	add r0, r3, r0, asr #16
	strh r0, [r1, #0xfe]
	cmp r7, #0
	beq _02033E5C
	mov r6, #5
	ldr r0, _020342F8 ; =gAudioPlayer
	mov r1, r6
	bl _ZN11AudioPlayer10playEffectEi
	sub r1, r6, #6
	add r0, r4, #0x1000
	strh r1, [r0, #0xfe]
_02033E5C:
	add r0, r4, #0x1000
	ldrsb r1, [r0, #0xf6]
	tst r1, #0x10
	mvnne r1, #0
	strneh r1, [r0, #0xfe]
	add r1, r4, #0x1000
	ldrsh r0, [r1, #0xfe]
	cmp r0, #0
	ldrltsb r2, [r1, #0xf8]
	movlt r0, #0x64
	smulbblt r0, r2, r0
	strlth r0, [r1, #0xfe]
	add r0, r4, #0x1000
	ldrsb r0, [r0, #0xf6]
	tst r0, #8
	beq _02033ECC
	add r1, r4, #0x1100
	add r0, r8, #0x1000
	ldr r0, [r0, #0x3e0]
	ldrsh r2, [r1]
	mov r0, r0, lsl #0x10
	add r0, r2, r0, asr #16
	strh r0, [r1]
	ldrsh r2, [r1]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl11setAlphaAllEih
_02033ECC:
	mov r6, #1
	b _0203410C
_02033ED4:
	add r0, r4, #0x1000
	ldrsb r1, [r0, #0xf7]
	ldrsh r3, [r0, #0xfa]
	add r2, r1, #1
	add r1, r4, r2, lsl #2
	add r1, r1, #0x200
	ldrsh r1, [r1, #0xa0]
	cmp r3, r1
	bne _02033F14
	strb r2, [r0, #0xf7]
	ldrsb r0, [r0, #0xf7]
	add r1, r4, #0x1100
	add r0, r4, r0, lsl #2
	add r0, r0, #0x200
	ldrh r0, [r0, #0xa2]
	strh r0, [r1, #6]
_02033F14:
	mov r9, #0
	add r0, r4, #0x1000
	b _02034020
_02033F20:
	mul r2, r9, r10
	ldrsh r3, [r0, #0xfa]
	ldrsh r1, [r4, r2]
	cmp r3, r1
	bne _0203401C
	add r5, r4, #0x1000
	add r0, r4, r2
	ldrsb r11, [r5, #0xf9]
	ldrb r3, [r0, #2]
	mov r1, #0x8a
	add r2, r4, r11, lsl #3
	add r3, r11, r3
	sub r3, r3, #1
	add r3, r4, r3, lsl #3
	add r3, r3, #0x200
	add r2, r2, #0x200
	ldrsh r12, [r2, #0xe0]
	ldrsh r11, [r3, #0xe0]
	ldrsh r2, [r3, #0xe4]
	add r3, r12, r11
	add r2, r3, r2
	add r2, r2, r2, lsr #31
	mov r2, r2, asr #1
	strh r2, [r0, #6]
	ldrsb r3, [r5, #0xf9]
	add r2, r4, #0xe00
	ldr r5, _020342E4 ; =g3DPlaneCtrl
	add r3, r4, r3, lsl #3
	add r3, r3, #0x200
	ldrsh r11, [r3, #0xe2]
	mov r3, #2
	smulbb r11, r11, r1
	ldr r1, _020342F0 ; =0x51EB851F
	smull lr, r12, r1, r11
	mov r1, r11, lsr #0x1f
	add r12, r1, r12, asr #5
	strh r12, [r0, #8]
	mov r1, #1
	str r1, [sp]
	ldrsh r1, [r2, #0xe0]
	ldrb r2, [r0, #3]
	ldr r0, [r5]
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	mov r11, #0x2a
	mla r3, r9, r11, r4
	ldrsh r1, [r3, #8]
	add r0, r4, #0xe00
	str r1, [sp]
	ldrsh r1, [r0, #0xe0]
	ldrb r2, [r3, #3]
	ldrsh r3, [r3, #6]
	ldr r0, [r5]
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #8
	str r0, [sp]
	mla r3, r9, r11, r4
	add r1, r8, #0x1000
	ldrb r2, [r3, #3]
	ldrsh r1, [r1, #0xf8]
	ldrb r3, [r3, #4]
	ldr r0, [r5]
	bl _ZN12C3DPlaneCtrl8setTexWHEiiss
	b _02034028
_0203401C:
	add r9, r9, #1
_02034020:
	cmp r9, #0x10
	blt _02033F20
_02034028:
	mov r0, #1
	str r0, [sp]
	add r0, r4, #0x1000
	ldrsb r2, [r0, #0xf9]
	ldr r5, _020342E4 ; =g3DPlaneCtrl
	ldr r1, [r4, #0xee4]
	ldr r0, [r5]
	add r2, r2, #1
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r0, r4, #0x1000
	ldrsb r2, [r0, #0xf9]
	add r1, r4, #0x1100
	ldrh r3, [r1, #6]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	add r2, r2, #1
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	cmp r6, #0
	ldrne r0, [r4, #0xeec]
	cmpne r0, #0
	ble _020340D4
	cmp r7, #0
	beq _020340A0
	add r0, r4, #0x1000
	ldrsb r0, [r0, #0xf9]
	cmp r0, #0
	bne _020340D4
	cmp r7, #0
	beq _020340D4
_020340A0:
	add r0, r4, #0x1000
	ldrsb r3, [r0, #0xf9]
	ldr r1, _020342FC ; =0x55555556
	mov r2, #3
	smull r0, r5, r1, r3
	add r5, r5, r3, lsr #31
	smull r0, r1, r2, r5
	subs r5, r3, r0
	bne _020340D4
	ldr r1, [r4, #0xeec]
	ldr r0, _020342F8 ; =gAudioPlayer
	bl _ZN11AudioPlayer10playEffectEi
	mov r6, #0
_020340D4:
	add r0, r4, #0x1000
	ldrsb r1, [r0, #0xf9]
	ldrsh r5, [r0, #0xfa]
	ldrsh r3, [r0, #0xfe]
	add r1, r1, #1
	strb r1, [r0, #0xf9]
	ldrsb r2, [r0, #0xf9]
	ldrsb r1, [r0, #0xf8]
	add r5, r5, #1
	sub r3, r3, #0x64
	strh r5, [r0, #0xfa]
	strh r3, [r0, #0xfe]
	cmp r2, r1
	bge _0203411C
_0203410C:
	add r0, r4, #0x1000
	ldrsh r0, [r0, #0xfe]
	cmp r0, #0x64
	bgt _02033ED4
_0203411C:
	add r0, r4, #0x1000
	ldrsb r2, [r0, #0xf9]
	ldrsb r1, [r0, #0xf8]
	cmp r2, r1
	blt _020342D8
	ldr r0, [r0, #0xf0]
	cmp r0, #0
	ldreq r0, [r8, #0x10]
	orreq r0, r0, #4
	streq r0, [r8, #0x10]
_02034144:
	add r0, r4, #0x1000
	ldrsb r1, [r0, #0xf5]
	add r1, r1, #1
	strb r1, [r0, #0xf5]
	b _020342D8
_02034158:
	ldrsb r0, [r1, #0xf6]
	mov r6, #1
	tst r0, #8
	beq _020341AC
	add r1, r4, #0x1100
	add r0, r8, #0x1000
	ldr r0, [r0, #0x3e0]
	ldrsh r2, [r1]
	mov r0, r0, lsl #0x10
	add r0, r2, r0, asr #16
	strh r0, [r1]
	ldrsh r0, [r1]
	cmp r0, #0x80
	movgt r0, #0x80
	strgth r0, [r1]
	add r0, r4, #0x1100
	ldrsh r2, [r0]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl11setAlphaAllEih
_020341AC:
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	mov r3, r6
	mov r2, #2
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	add r0, r4, #0x1000
	ldr r1, [r0, #0xf0]
	cmp r1, #0
	bne _020341E8
	ldrsb r0, [r0, #0xf6]
	tst r0, #0x20
	bne _020342D8
	tst r0, #0x40
	movne r7, r6
	movne r6, #0
_020341E8:
	cmp r7, #0
	beq _020342D8
	cmp r6, #0
	beq _02034204
	ldr r0, _020342F8 ; =gAudioPlayer
	mov r1, #5
	bl _ZN11AudioPlayer10playEffectEi
_02034204:
	ldr r0, _02034300 ; =0x020AF8AC
	bl _ZN19CSceneScriptManager21clearFunctionSlotMaskEv
	add r1, r4, #0x1000
	ldrsb r2, [r1, #0xf5]
	add r0, r4, #0x1100
	mov r3, #0x20
	add r2, r2, #1
	strh r3, [r0]
	strb r2, [r1, #0xf5]
_02034228:
	add r0, r4, #0x1000
	ldrsb r0, [r0, #0xf6]
	mov r6, #2
	tst r0, #8
	beq _0203427C
	add r1, r4, #0x1100
	add r0, r8, #0x1000
	ldr r0, [r0, #0x3e0]
	ldrsh r2, [r1]
	mov r0, r0, lsl #0x10
	sub r0, r2, r0, asr #16
	strh r0, [r1]
	ldrsh r2, [r1]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl11setAlphaAllEih
	add r0, r4, #0x1100
	ldrsh r0, [r0]
	cmp r0, #0
	bgt _020342D8
_0203427C:
	add r0, r4, #0x1000
	ldr r1, [r0, #0xf0]
	mov r2, r6
	cmp r1, #0
	strneb r9, [r0, #0xf5]
	ldreq r1, [r8, #0x10]
	biceq r1, r1, #6
	streq r1, [r8, #0x10]
	streqb r10, [r0, #0xf6]
	ldr r0, [r5]
	ldr r1, [r4, #0xee4]
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0xe00
	ldrsh r1, [r0, #0xe0]
	ldr r0, [r5]
	mov r2, r6
	bl _ZN12C3DPlaneCtrl12clearFlagAllEit
	add r0, r4, #0x1000
	ldrsb r1, [r0, #0xf5]
	add r1, r1, #1
	strb r1, [r0, #0xf5]
_020342D0:
	mov r0, #1
	str r0, [sp, #0x20]
_020342D8:
	ldr r0, [sp, #0x20]
	add sp, sp, #0xb4
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020342E4: .word g3DPlaneCtrl
_020342E8: .word 0x00007FFF
_020342EC: .word gFont12Manager
_020342F0: .word 0x51EB851F
_020342F4: .word gRubi8Manager
_020342F8: .word gAudioPlayer
_020342FC: .word 0x55555556
_02034300: .word unk_020AF8AC
	arm_func_end FUN_02033998

	arm_func_start FUN_02034304
FUN_02034304: ; 0x02034304
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0xc
	ldr r2, _020345A0 ; =0x0208C37C
	mov r7, r1
	ldrh r5, [r2]
	ldrh r4, [r2, #2]
	ldrh r3, [r2, #4]
	ldrh r2, [r2, #6]
	ldrsb r1, [r7, #0xa]
	strh r4, [sp, #6]
	strh r2, [sp, #0xa]
	mov r8, r0
	strh r5, [sp, #4]
	strh r3, [sp, #8]
	cmp r1, #0
	mov r4, #2
	ldr r9, _020345A4 ; =g3DPlaneCtrl
	add r2, sp, #4
	mov r6, #1
	bne _02034384
	ldrsb r0, [r7, #0xe]
	cmp r0, #0
	ble _02034384
	sub r0, r0, #1
	mov r1, r0, lsl #2
	add r0, r2, r0, lsl #2
	ldrsh r1, [r2, r1]
	ldrsh r0, [r0, #2]
	mov r1, r1, lsl #0xc
	mov r0, r0, lsl #0xc
	str r1, [r7, #0x18]
	str r0, [r7, #0x1c]
_02034384:
	ldrsb r0, [r7, #0xd]
	cmp r0, #1
	beq _0203439C
	cmp r0, #2
	beq _020343AC
	b _020343BC
_0203439C:
	mov r0, r8
	mov r1, r7
	bl FUN_020345a8
	b _020343B8
_020343AC:
	mov r0, r8
	mov r1, r7
	bl FUN_02034654
_020343B8:
	mov r6, r0
_020343BC:
	ldrsb r2, [r7, #0xc]
	cmp r2, #0
	ldrgtsb r0, [r7, #0xa]
	cmpgt r0, #0
	ble _02034570
	cmp r0, #0x14
	beq _02034570
	ldr r1, [r7, #0x10]
	ldr r0, [r7, #0x14]
	cmp r2, #5
	mov r4, r1, asr #0xc
	mov r5, r0, asr #0xc
	addls pc, pc, r2, lsl #2
	b _0203453C
_020343F4: ; jump table
	b _0203453C ; case 0
	b _0203440C ; case 1
	b _02034490 ; case 2
	b _02034490 ; case 3
	b _02034490 ; case 4
	b _02034464 ; case 5
_0203440C:
	ldr r2, [r8, #0x1c]
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r2, #0
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r1, [r8, #0x24]
	ldrsb r2, [r7, #0xf]
	and r3, r1, #0xff
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	bl _ZN12C3DPlaneCtrl6setTexEiih
_0203444C:
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r2, #5
	mov r3, #2
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	b _0203453C
_02034464:
	ldr r2, [r8, #0x1c]
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r2, #0
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	mov r3, r2
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	b _0203444C
_02034490:
	ldr r2, [r8, #0x20]
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	and r2, r2, #0xff
	bl _ZN12C3DPlaneCtrl9setTexAllEih
	mov r10, #0
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	mov r2, r10
	mov r3, r10
	bl _ZN12C3DPlaneCtrl16setGraphicIdxAllEihb
	ldr r1, [r8, #0x28]
	mov r8, #5
	and r3, r1, #0xff
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r2, r8
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r10, [sp]
	ldrsb r3, [r7, #0xc]
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r2, r8
	sub r3, r3, #2
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	sub r0, r5, #6
	mov r0, r0, lsl #0x10
	mov r0, r0, asr #0x10
	str r0, [sp]
	add r3, r4, #8
	mov r3, r3, lsl #0x10
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r2, r8
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r2, r8
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
_0203453C:
	ldrsh r1, [r7, #4]
	mov r2, r4, lsl #0x10
	mov r3, r5, lsl #0x10
	ldr r0, [r9]
	mov r2, r2, asr #0x10
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiss
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	mov r2, #2
	mov r3, #1
	bl _ZN12C3DPlaneCtrl7setFlagEitb
	b _02034594
_02034570:
	ldrsh r1, [r7, #4]
	ldr r0, [r9]
	mov r2, r4
	bl _ZN12C3DPlaneCtrl9clearFlagEit
	ldrsh r1, [r7, #2]
	ldr r0, [r9]
	mov r3, r4
	mov r2, #5
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
_02034594:
	mov r0, r6
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_020345A0: .word unk_0208C37C
_020345A4: .word g3DPlaneCtrl
	arm_func_end FUN_02034304

	arm_func_start FUN_020345a8
FUN_020345a8: ; 0x020345A8
	ldrsb r3, [r1, #0xa]
	mov r0, #1
	cmp r3, #0xb
	bgt _020345DC
	cmp r3, #0xa
	blt _020345D0
	beq _02034604
	cmp r3, #0xb
	beq _0203461C
	b _02034640
_020345D0:
	cmp r3, #0
	beq _020345E8
	b _02034640
_020345DC:
	cmp r3, #0x14
	beq _02034628
	b _02034640
_020345E8:
	ldr r12, [r1, #0x18]
	ldr r3, [r1, #0x1c]
	mov r2, #0xa
	str r12, [r1, #0x10]
	str r3, [r1, #0x14]
	strb r2, [r1, #0xa]
	bx lr
_02034604:
	ldrsb r2, [r1, #0xb]
	cmp r2, #0
	addne r2, r3, #1
	moveq r0, #0
	strneb r2, [r1, #0xa]
	bx lr
_0203461C:
	mov r2, #0x14
	strb r2, [r1, #0xa]
	bx lr
_02034628:
	ldrsb r2, [r1, #0xb]
	cmp r2, #0
	moveq r2, #0
	movne r0, #0
	streqb r2, [r1, #0xa]
	bx lr
_02034640:
	ldrsb r2, [r1, #0xb]
	cmp r2, #0
	moveq r2, #0xb
	streqb r2, [r1, #0xa]
	bx lr
	arm_func_end FUN_020345a8

	arm_func_start FUN_02034654
FUN_02034654: ; 0x02034654
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r1
	ldrsb r3, [r5, #0xa]
	mov r4, #1
	cmp r3, #0xa
	bgt _02034690
	bge _02034704
	cmp r3, #1
	bgt _0203476C
	cmp r3, #0
	blt _0203476C
	beq _020346AC
	cmp r3, #1
	beq _020346CC
	b _0203476C
_02034690:
	cmp r3, #0xb
	bgt _020346A0
	beq _02034720
	b _0203476C
_020346A0:
	cmp r3, #0x14
	beq _02034758
	b _0203476C
_020346AC:
	ldr r0, [r5, #0x18]
	ldr r1, [r5, #0x1c]
	sub r2, r0, #0x100000
	add r0, r3, #1
	str r2, [r5, #0x10]
	str r1, [r5, #0x14]
	strb r0, [r5, #0xa]
	b _0203477C
_020346CC:
	add r0, r0, #0x1000
	ldr r1, [r5, #0x18]
	ldr r0, [r0, #0x3e0]
	ldr r2, [r5, #0x10]
	add r1, r1, #0x40000
	mov r3, #0xcd
	bl FUN_02030740
	ldr r1, [r5, #0x18]
	str r0, [r5, #0x10]
	cmp r0, r1
	blt _0203477C
	mov r0, #0xa
	str r1, [r5, #0x10]
	strb r0, [r5, #0xa]
_02034704:
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	ldrnesb r0, [r5, #0xa]
	moveq r4, #0
	addne r0, r0, #1
	strneb r0, [r5, #0xa]
	b _0203477C
_02034720:
	add r0, r0, #0x1000
	ldr r1, [r5, #0x18]
	ldr r0, [r0, #0x3e0]
	ldr r2, [r5, #0x10]
	sub r1, r1, #0x140000
	mov r3, #0xcd
	bl FUN_02030740
	ldr r1, [r5, #0x18]
	str r0, [r5, #0x10]
	sub r1, r1, #0x100000
	cmp r0, r1
	movle r0, #0x14
	strleb r0, [r5, #0xa]
	b _0203477C
_02034758:
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	movne r4, #0
	moveq r0, #0
	b _02034778
_0203476C:
	ldrsb r0, [r5, #0xb]
	cmp r0, #0
	moveq r0, #0xb
_02034778:
	streqb r0, [r5, #0xa]
_0203477C:
	mov r0, r4
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end FUN_02034654

	arm_func_start FUN_02034784
FUN_02034784: ; 0x02034784
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0xb8
	ldr r4, _02034F20 ; =0x0208FC3C
	mov r11, r3
	add r3, sp, #0x2c
	mov r10, r1
	str r0, [sp, #0x14]
	mov r6, r2
	ldmia r4, {r0, r1, r2}
	stmia r3, {r0, r1, r2}
	mov r4, #6
	cmp r11, #0
	movgt r1, r4
	ldrsb r0, [r10, #0xd1]
	movle r1, #0xa
	ldrsb r3, [r10, #0xce]
	add r5, r1, r0, lsl #1
	mov r1, #1
	mov r2, #0
	cmp r3, #0xa
	str r1, [sp, #0x18]
	bgt _02034814
	mov r7, #0
	cmp r3, #0xa
	ldrge r11, _02034F24 ; =g3DPlaneCtrl
	movge r6, r7
	bge _02034CDC
	cmp r3, #1
	bgt _02034C94
	cmp r3, #0
	blt _02034C94
	beq _02034820
	cmp r3, #1
	mov r8, r7
	beq _02034A64
	b _02034C94
_02034814:
	cmp r3, #0x14
	beq _02034EFC
	b _02034C94
_02034820:
	ldrsb r1, [r10, #0xcf]
	ldr r5, _02034F24 ; =g3DPlaneCtrl
	mov r11, #1
	cmp r1, #0
	addle sp, sp, #0xb8
	movle r0, r7
	ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	ldrsb r1, [r10, #0xd2]
	mov r9, #0
	add r6, sp, #0x38
	cmp r1, #0
	eorne r0, r0, #1
	strneb r0, [r10, #0xd1]
	b _02034A44
_02034858:
	ldrsb r0, [r10, #0xd2]
	cmp r0, #0
	bge _020348C4
	ldrsb r1, [r10, #0xd1]
	mla r0, r1, r4, r10
	add r0, r0, r9, lsl #1
	ldrsh r1, [r0, #0xc0]
	cmp r1, #0
	beq _020348B4
	ldr r0, [r5]
	bl _ZN10C3DSprFile8freeVramEi
	ldrsb r2, [r10, #0xd1]
	ldr r0, [r5]
	mla r1, r2, r4, r10
	add r1, r1, r9, lsl #1
	ldrsh r1, [r1, #0xc0]
	bl _ZN10C3DSprFile7releaseEi
	ldrsb r2, [r10, #0xd1]
	ldr r0, [r5]
	mla r1, r2, r4, r10
	add r1, r1, r9, lsl #1
	ldrsh r1, [r1, #0xc0]
	bl _ZN10C3DSprFile7releaseEi
_020348B4:
	ldrsb r1, [r10, #0xd1]
	mla r0, r1, r4, r10
	add r0, r0, r9, lsl #1
	strh r7, [r0, #0xc0]
_020348C4:
	ldrsb r1, [r10, #0xd1]
	mla r0, r1, r4, r10
	add r0, r0, r9, lsl #1
	ldrsh r0, [r0, #0xc0]
	cmp r0, #0
	bne _02034A40
	ldr r1, _02034F28 ; =0x0208FD7C
	mov r0, r6
	bl STD_CopyString
	ldrsb r3, [r10, #0xd1]
	mov r0, #0x60
	mov r2, r9, lsl #5
	mla r1, r3, r0, r10
	ldrsb r0, [r2, r1]
	cmp r0, #0x2a
	beq _02034938
	add r1, r1, r2
	mov r0, r6
	bl STD_ConcatenateString
	cmp r9, #2
	mov r0, r6
	beq _02034924
	ldr r1, _02034F2C ; =0x0208FD90
	b _02034928
_02034924:
	ldr r1, _02034F30 ; =0x0208FD98
_02034928:
	bl STD_ConcatenateString
	str r7, [sp, #0x24]
	str r7, [sp, #0x28]
	b _020349E0
_02034938:
	add r1, sp, #0x2c
	ldr r1, [r1, r9, lsl #2]
	mov r0, r6
	bl STD_ConcatenateString
	ldrsb r1, [r10, #0xd1]
	mov r0, #0x60
	mla r0, r1, r0, r10
	add r0, r0, r9, lsl #5
	add r0, r0, #1
	bl atoi
	mov r8, r0
	ldr r0, [sp, #0x14]
	add r0, r0, r9, lsl #2
	ldr r0, [r0, #0x54]
	cmp r0, #0
	beq _02034990
	mov r1, r8
	add r2, sp, #0x28
	add r3, sp, #0x24
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	bne _020349E0
_02034990:
	cmp r9, #0
	beq _020349AC
	cmp r9, #1
	beq _020349C0
	cmp r9, #2
	beq _020349D0
	b _02034A40
_020349AC:
	ldr r1, _02034F34 ; =0x0208FDA0
	mov r2, r8
	mov r0, r6
_020349B8:
	bl sprintf
	b _02034A40
_020349C0:
	mov r2, r8
	mov r0, r6
	ldr r1, _02034F38 ; =0x0208FDA8
	b _020349B8
_020349D0:
	mov r2, r8
	mov r0, r6
	ldr r1, _02034F3C ; =0x0208FDB0
	b _020349B8
_020349E0:
	cmp r9, #2
	beq _02034A00
	ldr r3, [sp, #0x24]
	ldr r2, [sp, #0x28]
	ldr r0, [r5]
	mov r1, #5
	stmia sp, {r7, r11}
	b _02034A18
_02034A00:
	ldr r3, [sp, #0x24]
	ldr r2, [sp, #0x28]
	ldr r0, [r5]
	mov r1, #3
	str r7, [sp]
	str r7, [sp, #4]
_02034A18:
	str r7, [sp, #8]
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
	mov r2, r6
	mov r3, r11
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	ldrsb r2, [r10, #0xd1]
	mla r1, r2, r4, r10
	add r1, r1, r9, lsl #1
	strh r0, [r1, #0xc0]
_02034A40:
	add r9, r9, #1
_02034A44:
	cmp r9, #3
	blt _02034858
	ldrsb r0, [r10, #0xce]
	mov r1, #0
	strb r1, [r10, #0xd2]
_02034A58:
	add r0, r0, #1
	strb r0, [r10, #0xce]
	b _02034F14
_02034A64:
	mla r1, r0, r4, r10
	ldrsh r1, [r1, #0xc0]
	ldr r7, _02034F24 ; =g3DPlaneCtrl
	cmp r1, #0
	beq _02034A8C
	ldr r0, _02034F24 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	bgt _02034F14
_02034A8C:
	ldrsb r1, [r10, #0xd1]
	mla r0, r1, r4, r10
	ldrsh r1, [r0, #0xc2]
	cmp r1, #0
	beq _02034AB4
	ldr r0, _02034F24 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	bgt _02034F14
_02034AB4:
	ldrsb r1, [r10, #0xd1]
	mla r0, r1, r4, r10
	ldrsh r1, [r0, #0xc4]
	cmp r1, #0
	beq _02034ADC
	ldr r0, _02034F24 ; =g3DPlaneCtrl
	ldr r0, [r0]
	bl _ZN10C3DSprFile11tryFinalizeEi
	cmp r0, #0
	bgt _02034F14
_02034ADC:
	mov r0, #0xc0
	mul r1, r11, r0
	mov r0, #0x32
	mul r2, r11, r0
	rsb r0, r1, #0x80
	mov r0, r0, lsl #0x10
	rsb r1, r2, #0x32
	mov r0, r0, asr #0x10
	mov r9, #0
	and r11, r1, #0xff
	str r0, [sp, #0x20]
	b _02034BB8
_02034B0C:
	ldrsb r2, [r10, #0xd1]
	ldr r0, [r7]
	mla r1, r2, r4, r10
	add r1, r1, r9, lsl #1
	ldrsh r1, [r1, #0xc0]
	bl _ZN12C3DPlaneCtrl17convertTilesToTexEi
	ldrsb r3, [r10, #0xd1]
	ldr r0, [r7]
	mov r2, r8
	mla r1, r3, r4, r10
	add r1, r1, r9, lsl #1
	ldrsh r1, [r1, #0xc0]
	mov r3, r8
	bl _ZN10C3DSprFile10loadToVramEihi
	ldrsb r12, [r10, #0xd1]
	ldr r0, [r7]
	mov r1, r6
	mla r3, r12, r4, r10
	add r3, r3, r9, lsl #1
	ldrsh r3, [r3, #0xc0]
	add r2, r5, r9
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl6setTexEiih
	str r8, [sp]
	ldr r0, [r7]
	mov r1, r6
	add r2, r5, r9
	mov r3, r8
	bl _ZN12C3DPlaneCtrl13setGraphicIdxEiiib
	str r8, [sp]
	ldr r0, [r7]
	mov r1, r6
	add r2, r5, r9
	mov r3, r11
	bl _ZN12C3DPlaneCtrl12setPosAnchorEiihh
	mov r0, #0x40
	str r0, [sp]
	ldr r0, [r7]
	ldr r3, [sp, #0x20]
	mov r1, r6
	add r2, r5, r9
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r9, r9, #1
_02034BB8:
	cmp r9, #2
	blt _02034B0C
	ldrsb r1, [r10, #0xd1]
	mov r7, #6
	ldr r8, _02034F24 ; =g3DPlaneCtrl
	mla r0, r1, r7, r10
	ldrsh r1, [r0, #0xc4]
	ldr r0, [r8]
	mov r4, #0
	bl _ZN10C3DSprFile14getSpriteSheetEi
	movs r1, r0
	beq _02034BFC
	ldr r2, _02034F40 ; =gPalSkinFaceFile
	ldrb r0, [r10, #0xcc]
	ldr r1, [r1, #4]
	ldr r2, [r2]
	bl FUN_ov16_020f0c48
_02034BFC:
	ldrsb r1, [r10, #0xd1]
	mov r2, r4
	mov r3, r4
	mla r0, r1, r7, r10
	ldrsh r1, [r0, #0xc4]
	ldr r0, [r8]
	bl _ZN10C3DSprFile10loadToVramEihi
	ldrsb r3, [r10, #0xd1]
	ldr r0, [r8]
	mov r1, r6
	mla r2, r3, r7, r10
	ldrsh r3, [r2, #0xc4]
	add r2, r5, #1
	and r3, r3, #0xff
	bl _ZN12C3DPlaneCtrl7setPlttEiih
	ldr r0, [r8]
	mov r3, r4
	mov r1, r6
	add r2, r5, #1
	bl _ZN12C3DPlaneCtrl10setPlttIdxEiih
	ldrsb r0, [r10, #0xcf]
	cmp r0, #2
	beq _02034C60
	ldr r4, _02034F44 ; =0x00007FFF
	b _02034C64
_02034C60:
	ldr r4, _02034F48 ; =0x0000318C
_02034C64:
	ldr r0, [r8]
	mov r1, r6
	mov r2, r5
	mov r3, r4
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	ldr r0, [r8]
	mov r1, r6
	mov r3, r4
	add r2, r5, #1
	bl _ZN12C3DPlaneCtrl12setColorMaskEiit
	ldrsb r0, [r10, #0xce]
	b _02034A58
_02034C94:
	ldrsb r0, [r10, #0xd0]
	cmp r0, #1
	beq _02034CAC
	cmp r0, #2
	beq _02034CC4
	b _02034F14
_02034CAC:
	ldr r0, [sp, #0x14]
	mov r1, r10
	mov r2, r6
	mov r3, r11
	bl FUN_02034f64
	b _02034F14
_02034CC4:
	ldr r0, [sp, #0x14]
	mov r1, r10
	mov r2, r6
	mov r3, r11
	bl FUN_020350dc
	b _02034F14
_02034CDC:
	ldrsb r2, [r10, #0xd2]
	mov r1, r7
	str r1, [sp, #0x18]
	cmp r2, #0
	beq _02034ED8
	cmp r2, #0
	bge _02034ED0
	eor r0, r0, #1
	mov r0, r0, lsl #0x18
	mov r0, r0, asr #0x18
	mov r9, r1
	str r0, [sp, #0x1c]
	mov r0, r0
	mov r1, #0x60
	mla r7, r0, r4, r10
	mla r4, r0, r1, r10
	add r5, sp, #0x38
	b _02034EBC
_02034D24:
	add r0, r7, r9, lsl #1
	ldrsh r1, [r0, #0xc0]
	cmp r1, #0
	beq _02034D64
	ldr r0, [r11]
	bl _ZN10C3DSprFile8freeVramEi
	add r0, r7, r9, lsl #1
	ldrsh r1, [r0, #0xc0]
	ldr r0, [r11]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r7, r9, lsl #1
	ldrsh r1, [r0, #0xc0]
	ldr r0, [r11]
	bl _ZN10C3DSprFile7releaseEi
	add r0, r7, r9, lsl #1
	strh r6, [r0, #0xc0]
_02034D64:
	ldr r1, _02034F4C ; =0x0208FDB8
	mov r0, r5
	bl STD_CopyString
	mov r1, r9, lsl #5
	ldrsb r0, [r1, r4]
	cmp r0, #0x2a
	beq _02034DB4
	add r1, r4, r1
	mov r0, r5
	bl STD_ConcatenateString
	cmp r9, #2
	mov r0, r5
	beq _02034DA0
	ldr r1, _02034F50 ; =0x0208FDCC
	b _02034DA4
_02034DA0:
	ldr r1, _02034F54 ; =0x0208FDD4
_02034DA4:
	bl STD_ConcatenateString
	str r6, [sp, #0x24]
	str r6, [sp, #0x28]
	b _02034E50
_02034DB4:
	add r1, sp, #0x2c
	ldr r1, [r1, r9, lsl #2]
	mov r0, r5
	bl STD_ConcatenateString
	add r0, r4, r9, lsl #5
	add r0, r0, #1
	bl atoi
	mov r8, r0
	ldr r0, [sp, #0x14]
	add r0, r0, r9, lsl #2
	ldr r0, [r0, #0x54]
	cmp r0, #0
	beq _02034E00
	mov r1, r8
	add r2, sp, #0x28
	add r3, sp, #0x24
	bl _ZN7Archive26PackHeaderGetOffsetAndSizeEPvmPlPm
	cmp r0, #0
	bne _02034E50
_02034E00:
	cmp r9, #0
	beq _02034E1C
	cmp r9, #1
	beq _02034E30
	cmp r9, #2
	beq _02034E40
	b _02034EB8
_02034E1C:
	ldr r1, _02034F58 ; =0x0208FDDC
	mov r2, r8
	mov r0, r5
_02034E28:
	bl sprintf
	b _02034EB8
_02034E30:
	mov r2, r8
	mov r0, r5
	ldr r1, _02034F5C ; =0x0208FDE4
	b _02034E28
_02034E40:
	mov r2, r8
	mov r0, r5
	ldr r1, _02034F60 ; =0x0208FDEC
	b _02034E28
_02034E50:
	cmp r9, #2
	beq _02034E80
	ldr r8, [sp, #0x24]
	ldr r3, [sp, #0x28]
	ldr r0, [r11]
	mov r2, #1
	str r6, [sp]
	stmib sp, {r2, r6}
	str r3, [sp, #0xc]
	mov r1, #5
	str r8, [sp, #0x10]
	b _02034EA4
_02034E80:
	ldr r3, [sp, #0x24]
	ldr r2, [sp, #0x28]
	ldr r0, [r11]
	mov r1, #3
	str r6, [sp]
	str r6, [sp, #4]
	str r6, [sp, #8]
	str r2, [sp, #0xc]
	str r3, [sp, #0x10]
_02034EA4:
	mov r2, r5
	mov r3, #1
	bl _ZN10C3DSprFile12loadFromPathEiPKcibbPvmm
	add r1, r7, r9, lsl #1
	strh r0, [r1, #0xc0]
_02034EB8:
	add r9, r9, #1
_02034EBC:
	cmp r9, #3
	blt _02034D24
	ldr r0, [sp, #0x1c]
	add r0, r0, #1
	strb r0, [r10, #0xd2]
_02034ED0:
	mov r0, #0xb
	strb r0, [r10, #0xce]
_02034ED8:
	ldrsb r0, [r10, #0xcf]
	cmp r0, #0
	movlt r0, #1
	strltb r0, [r10, #0xcd]
	ldrsb r0, [r10, #0xcd]
	cmp r0, #0
	movne r0, #0xb
	strneb r0, [r10, #0xce]
	b _02034F14
_02034EFC:
	ldrsb r0, [r10, #0xd2]
	strb r2, [r10, #0xce]
	cmp r0, #0
	moveq r0, #0
	streq r0, [sp, #0x18]
	streqb r0, [r10, #0xcf]
_02034F14:
	ldr r0, [sp, #0x18]
	add sp, sp, #0xb8
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02034F20: .word unk_0208FC3C
_02034F24: .word g3DPlaneCtrl
_02034F28: .word unk_0208FD7C
_02034F2C: .word unk_0208FD90
_02034F30: .word unk_0208FD98
_02034F34: .word unk_0208FDA0
_02034F38: .word unk_0208FDA8
_02034F3C: .word unk_0208FDB0
_02034F40: .word gPalSkinFaceFile
_02034F44: .word 0x00007FFF
_02034F48: .word 0x0000318C
_02034F4C: .word unk_0208FDB8
_02034F50: .word unk_0208FDCC
_02034F54: .word unk_0208FDD4
_02034F58: .word unk_0208FDDC
_02034F5C: .word unk_0208FDE4
_02034F60: .word unk_0208FDEC
	arm_func_end FUN_02034784

	arm_func_start FUN_02034f64
FUN_02034f64: ; 0x02034F64
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r1
	ldrsb r1, [r10, #0xd1]
	mov r8, r3
	mov r9, r2
	ldrsb r0, [r10, #0xce]
	mov r2, #6
	cmp r8, #0
	movle r2, #0xa
	add r6, r2, r1, lsl #1
	cmp r0, #2
	beq _02034FA0
	cmp r0, #0xb
	beq _02035058
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02034FA0:
	mov r0, #0x70
	mul r0, r8, r0
	rsb r0, r0, #0x80
	mov r0, r0, lsl #0x10
	mov r7, #0
	mov r5, r0, asr #0x10
	mov r11, #0x40
	ldr r4, _020350D8 ; =g3DPlaneCtrl
	b _02034FFC
_02034FC4:
	str r11, [sp]
	ldr r0, [r4]
	mov r1, r9
	mov r3, r5
	add r2, r6, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	mov r0, #1
	str r0, [sp]
	ldr r0, [r4]
	mov r1, r9
	add r2, r6, r7
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r7, r7, #1
_02034FFC:
	cmp r7, #2
	blt _02034FC4
	ldrsb r0, [r10, #0xd1]
	mov r1, #6
	cmp r8, #0
	movle r1, #0xa
	eor r0, r0, #1
	mov r7, #0
	add r6, r1, r0, lsl #1
	mov r5, #2
	ldr r4, _020350D8 ; =g3DPlaneCtrl
	b _02035044
_0203502C:
	ldr r0, [r4]
	mov r1, r9
	mov r3, r5
	add r2, r6, r7
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r7, r7, #1
_02035044:
	cmp r7, #2
	blt _0203502C
	mov r0, #0xa
	strb r0, [r10, #0xce]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02035058:
	ldrsb r0, [r10, #0xcd]
	cmp r0, #0
	moveq r0, #0
	streqb r0, [r10, #0xce]
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r0, #0xc0
	mul r0, r8, r0
	rsb r0, r0, #0x80
	mov r0, r0, lsl #0x10
	mov r7, #0
	mov r5, r0, asr #0x10
	mov r8, #0x40
	mov r11, #2
	ldr r4, _020350D8 ; =g3DPlaneCtrl
	b _020350C4
_02035094:
	str r8, [sp]
	ldr r0, [r4]
	mov r1, r9
	mov r3, r5
	add r2, r6, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r4]
	mov r1, r9
	add r2, r6, r7
	mov r3, r11
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	add r7, r7, #1
_020350C4:
	cmp r7, #2
	blt _02035094
	mov r0, #0x14
	strb r0, [r10, #0xce]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020350D8: .word g3DPlaneCtrl
	arm_func_end FUN_02034f64

	arm_func_start FUN_020350dc
FUN_020350dc: ; 0x020350DC
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r1
	mov r9, r2
	mov r4, r3
	ldrsb r2, [r10, #0xd1]
	ldrsb r1, [r10, #0xce]
	mov r3, #6
	cmp r4, #0
	movle r3, #0xa
	add r7, r3, r2, lsl #1
	cmp r1, #0xb
	bgt _02035130
	bge _02035258
	cmp r1, #3
	ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	cmp r1, #2
	ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	beq _0203513C
	cmp r1, #3
	beq _020351BC
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02035130:
	cmp r1, #0xc
	beq _0203526C
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_0203513C:
	mov r0, #0xc0
	mul r0, r4, r0
	rsb r0, r0, #0x80
	mov r0, r0, lsl #0x10
	mov r8, #0
	mov r5, r0, asr #0x10
	mov r6, #0x40
	mov r11, #1
	ldr r4, _02035338 ; =g3DPlaneCtrl
	b _02035198
_02035164:
	str r6, [sp]
	ldr r0, [r4]
	mov r1, r9
	mov r3, r5
	add r2, r7, r8
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	str r11, [sp]
	ldr r0, [r4]
	mov r1, r9
	add r2, r7, r8
	mov r3, #2
	bl _ZN12C3DPlaneCtrl7setFlagEiitb
	add r8, r8, #1
_02035198:
	cmp r8, #2
	blt _02035164
	ldrsb r0, [r10, #0xce]
	mov r1, #0xa
	str r1, [r10, #0xd8]
	add r0, r0, #1
	str r1, [r10, #0xd4]
	strb r0, [r10, #0xce]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_020351BC:
	add r0, r0, #0x1000
	ldr r1, [r10, #0xd4]
	ldr r0, [r0, #0x3e0]
	subs r0, r1, r0
	str r0, [r10, #0xd4]
	movmi r0, #0
	strmi r0, [r10, #0xd4]
	ldr r0, [r10, #0xd4]
	ldr r1, [r10, #0xd8]
	mov r0, r0, lsl #6
	bl _s32_div_f
	mov r8, r0
	add r0, r8, #0x70
	mul r1, r0, r4
	rsb r0, r1, #0x80
	mov r6, #0x40
	mov r2, r0, lsl #0x10
	mov r3, r2, asr #0x10
	ldr r5, _02035338 ; =g3DPlaneCtrl
	str r6, [sp]
	ldr r0, [r5]
	mov r1, r9
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r3, r8, #0x70
	mul r4, r3, r4
	str r6, [sp]
	rsb r3, r4, #0x80
	mov r3, r3, lsl #0x10
	ldr r0, [r5]
	mov r1, r9
	add r2, r7, #1
	mov r3, r3, asr #0x10
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r10, #0xd4]
	cmp r0, #0
	moveq r0, #0xa
	streqb r0, [r10, #0xce]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02035258:
	mov r2, #0xa
	add r1, r1, #1
	str r2, [r10, #0xd8]
	str r2, [r10, #0xd4]
	strb r1, [r10, #0xce]
_0203526C:
	add r0, r0, #0x1000
	ldr r1, [r10, #0xd4]
	ldr r0, [r0, #0x3e0]
	subs r0, r1, r0
	str r0, [r10, #0xd4]
	movmi r0, #0
	strmi r0, [r10, #0xd4]
	ldr r0, [r10, #0xd4]
	ldr r1, [r10, #0xd8]
	mov r0, r0, lsl #6
	bl _s32_div_f
	rsb r8, r0, #0x40
	add r0, r8, #0x70
	mul r1, r0, r4
	rsb r0, r1, #0x80
	mov r6, #0x40
	mov r2, r0, lsl #0x10
	mov r3, r2, asr #0x10
	ldr r5, _02035338 ; =g3DPlaneCtrl
	str r6, [sp]
	ldr r0, [r5]
	mov r1, r9
	mov r2, r7
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	add r0, r8, #0x70
	mul r1, r0, r4
	rsb r0, r1, #0x80
	mov r1, r0, lsl #0x10
	str r6, [sp]
	mov r3, r1, asr #0x10
	ldr r0, [r5]
	mov r1, r9
	add r2, r7, #1
	bl _ZN12C3DPlaneCtrl6setPosEiiss
	ldr r0, [r10, #0xd4]
	cmp r0, #0
	ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
	mov r4, #2
	ldr r0, [r5]
	mov r1, r9
	mov r2, r7
	mov r3, r4
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	ldr r0, [r5]
	mov r1, r9
	mov r3, r4
	add r2, r7, #1
	bl _ZN12C3DPlaneCtrl9clearFlagEiit
	mov r0, #0x14
	strb r0, [r10, #0xce]
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02035338: .word g3DPlaneCtrl
	arm_func_end FUN_020350dc

	arm_func_start _ZN15CSceneDirection12loadStageMapEiPci
_ZN15CSceneDirection12loadStageMapEiPci: ; 0x0203533C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0xc
	add r0, r0, #0xa70
	add r4, r0, #0x3000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldr r6, _02035440 ; =g3DGameMap
	mov r8, r2
	ldr r0, [r6]
	mov r1, r8
	mov r5, r3
	bl _ZN10C3DGameMap14findNodeByNameEPKc
	str r0, [r4, #4]
	cmp r0, #0
	bge _020353DC
	mov r7, #1
	ldr r0, [r6]
	mov r1, r8
	mov r2, r7
	bl _ZN10C3DGameMap9loadModelEPKci
	str r0, [r4, #4]
	str r7, [sp]
	mov r2, #0
	str r2, [sp, #4]
	ldr r0, [r6]
	ldr r1, [r4, #4]
	mov r3, r8
	bl _ZN10C3DGameMap11loadTextureEiiPKcbb
	ldr r1, [r4, #4]
	ldr r0, [r6]
	mov r2, r8
	mov r3, r7
	bl _ZN10C3DGameMap10loadMotionEiPKci
	ldr r0, [r6]
	ldr r0, [r0, #0x18]
	cmp r0, #0
	strneb r7, [r0, #0x28]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x10
	b _020353E4
_020353DC:
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x20
_020353E4:
	strh r0, [r4, #0xa]
	ldr r0, [r4, #4]
	cmp r0, #0
	addeq sp, sp, #0xc
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	cmp r5, #0
	beq _02035428
	mov r3, #0
	str r3, [sp]
	str r3, [sp, #4]
	str r3, [sp, #8]
	ldr r0, _02035440 ; =g3DGameMap
	ldr r1, [r4, #4]
	ldr r0, [r0]
	ldr r2, _02035444 ; =0x0209A7F4
	bl _ZN10C3DGameMap17setFieldTransformEiPK7VecFx32iiPKlS4_
_02035428:
	ldrh r1, [r4, #0xa]
	mov r0, #1
	orr r1, r1, #1
	strh r1, [r4, #0xa]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02035440: .word g3DGameMap
_02035444: .word unk_0209A7F4
	arm_func_end _ZN15CSceneDirection12loadStageMapEiPci

	arm_func_start _ZN15CSceneDirection15releaseStageMapEi
_ZN15CSceneDirection15releaseStageMapEi: ; 0x02035448
	stmfd sp!, {r4, lr}
	add r0, r0, #0xa70
	add r2, r0, #0x3000
	mov r0, #0x28
	mla r4, r1, r0, r2
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r4, pc}
	tst r0, #0x20
	bne _02035480
	ldr r0, _02035494 ; =g3DGameMap
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl _ZN10C3DGameMap10unloadSlotEi
_02035480:
	mov r0, r4
	mov r1, #0
	mov r2, #0x28
	bl MI_CpuFill8
	ldmfd sp!, {r4, pc}
_02035494: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection15releaseStageMapEi

	arm_func_start _ZN15CSceneDirection16isStageMapLoadedEi
_ZN15CSceneDirection16isStageMapLoadedEi: ; 0x02035498
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0xa70
	add r2, r0, #0x3000
	mov r0, #0x28
	mla r5, r1, r0, r2
	ldrh r0, [r5, #0xa]
	tst r0, #1
	moveq r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _020354FC ; =g3DGameMap
	ldr r1, [r5, #4]
	ldr r0, [r4]
	bl _ZN10C3DGameMap12activateSlotEi
	cmp r0, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r1, [r5, #4]
	ldr r0, [r4]
	mov r2, #0x100
	bl _ZN10C3DGameMap12setSlotFlagsEim
	ldr r0, [r4]
	mov r1, #2
	bl _ZN10C3DGameMap11setAnimModeEm
	mov r0, #1
	ldmfd sp!, {r3, r4, r5, pc}
_020354FC: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection16isStageMapLoadedEi

	arm_func_start _ZN15CSceneDirection16getStageMapFlagsEi
_ZN15CSceneDirection16getStageMapFlagsEi: ; 0x02035500
	mov r2, #0x28
	mla r0, r1, r2, r0
	add r0, r0, #0x3a00
	ldrh r0, [r0, #0x7a]
	tst r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection16getStageMapFlagsEi

	arm_func_start _ZN15CSceneDirection13setStageMapAtEiP7VecFx32illi
_ZN15CSceneDirection13setStageMapAtEiP7VecFx32illi: ; 0x0203551C
	stmfd sp!, {r4, r5, r6, r7, lr}
	sub sp, sp, #0x14
	add r0, r0, #0xa70
	add r4, r0, #0x3000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	mov r6, r2
	mov r7, r3
	tst r0, #1
	addeq sp, sp, #0x14
	ldmeqfd sp!, {r4, r5, r6, r7, pc}
	ldr r0, [sp, #0x30]
	cmp r0, #0
	subgt r5, r0, #1
	movgt r0, #0
	bgt _02035590
	cmp r7, #0
	movlt r5, #0
	movlt r0, r5
	blt _02035590
	ldr r0, _020355F0 ; 0x02099EF0
	mov r1, r7
	ldr r0, [r0]
	mov r2, #0
	bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
	ldrb r5, [r0, #0x1a]
	mov r0, r7
	bl _Z21GetUnitPitchSideByIdxi
_02035590:
	ldr r1, [sp, #0x28]
	mov r2, #0
	cmp r1, #0
	str r2, [sp, #0xc]
	addne r1, sp, #0x28
	strne r1, [sp, #0xc]
	ldr r1, [sp, #0x2c]
	str r2, [sp, #0x10]
	cmp r1, #0
	addne r1, sp, #0x2c
	strne r1, [sp, #0x10]
	str r0, [sp]
	ldr r1, [sp, #0xc]
	ldr r0, [sp, #0x10]
	str r1, [sp, #4]
	str r0, [sp, #8]
	ldr r0, _020355F4 ; =g3DGameMap
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r6
	mov r3, r5
	bl _ZN10C3DGameMap17setFieldTransformEiPK7VecFx32iiPKlS4_
	add sp, sp, #0x14
	ldmfd sp!, {r4, r5, r6, r7, pc}
_020355F0: .word gUtilGame
_020355F4: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection13setStageMapAtEiP7VecFx32illi

	arm_func_start _ZN15CSceneDirection12moveStageMapEiilllil
_ZN15CSceneDirection12moveStageMapEiilllil: ; 0x020355F8
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x28
	mov r4, #0x28
	mul r4, r1, r4
	add r0, r0, #0xa70
	add r0, r0, #0x3000
	ldr r5, [sp, #0x48]
	adds r4, r0, r4
	mov r7, r2
	mov r6, r3
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r0, _02035754 ; =g3DGameMap
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl _ZN10C3DGameMap14getTranslationEi
	ldr r12, [sp, #4]
	ldr r3, [sp, #8]
	ldr r2, [sp, #0xc]
	ldr r1, [sp, #0x40]
	ldr r0, [sp, #0x44]
	str r12, [sp, #0x1c]
	str r3, [sp, #0x20]
	str r2, [sp, #0x24]
	str r6, [sp, #0x10]
	str r1, [sp, #0x14]
	str r0, [sp, #0x18]
	cmp r7, #0
	beq _02035690
	add r1, sp, #0x10
	add r0, sp, #0x1c
	mov r2, r1
	bl VEC_Add
_02035690:
	ldr r0, [sp, #0x4c]
	cmp r0, #0
	beq _020356B4
	add r0, sp, #0x1c
	add r1, sp, #0x10
	bl VEC_Distance
	ldr r1, [sp, #0x4c]
	bl FX_Div
	mov r5, r0, asr #0xc
_020356B4:
	cmp r5, #0
	bne _020356E4
	ldr r1, [sp, #0x18]
	ldr r0, _02035754 ; =g3DGameMap
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl _ZN10C3DGameMap14setTranslationEilll
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_020356E4:
	add r0, sp, #0x10
	add r1, sp, #0x1c
	mov r2, r0
	bl VEC_Subtract
	ldr r0, [sp, #0x10]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5, lsl #0xc
	bl FX_Div
	ldr r1, [sp, #0x10]
	str r0, [sp, #0x18]
	str r1, [r4, #0x10]
	ldr r0, [sp, #0x14]
	str r0, [r4, #0x14]
	ldr r0, [sp, #0x18]
	str r0, [r4, #0x18]
	strh r5, [r4, #0xc]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02035754: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection12moveStageMapEiilllil

	arm_func_start _ZN15CSceneDirection14rotateStageMapEillli
_ZN15CSceneDirection14rotateStageMapEillli: ; 0x02035758
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x1c
	mov r4, #0x28
	mul r4, r1, r4
	add r0, r0, #0xa70
	add r0, r0, #0x3000
	ldr r6, [sp, #0x40]
	ldr r5, [sp, #0x44]
	adds r4, r0, r4
	mov r8, r2
	mov r7, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	cmp r5, #0
	bne _02035828
	ldr r0, _02035980 ; =0x0B60B60B
	mov r1, #0xb6
	umull r3, r10, r8, r0
	umull lr, r12, r7, r0
	umull r9, r5, r6, r0
	adds r3, r3, #0
	mla r10, r8, r1, r10
	mov r2, r8, asr #0x1f
	mla r10, r2, r0, r10
	adc r2, r10, #0x800
	mov r2, r2, lsl #4
	mla r12, r7, r1, r12
	mla r5, r6, r1, r5
	mov r3, r7, asr #0x1f
	mov r1, r6, asr #0x1f
	mla r12, r3, r0, r12
	adds r3, lr, #0
	adc r3, r12, #0x800
	mla r5, r1, r0, r5
	adds r0, r9, #0
	adc r0, r5, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [sp]
	ldr r0, _02035984 ; =g3DGameMap
	mov r3, r3, lsl #4
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r2, lsr #0x10
	mov r3, r3, lsr #0x10
	bl _ZN10C3DGameMap11setRotationEilll
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02035828:
	ldr r0, _02035984 ; =g3DGameMap
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl _ZN10C3DGameMap11getRotationEi
	ldr r9, [sp, #4]
	mov r3, #0x1680000
	umull r0, lr, r9, r3
	mov r9, r9, asr #0x1f
	adds r0, r0, #0x80000
	mla lr, r9, r3, lr
	ldr r2, [sp, #8]
	adc lr, lr, #0
	umull r12, r9, r2, r3
	mov r2, r2, asr #0x1f
	mov r0, r0, lsr #0x14
	orr r0, r0, lr, lsl #12
	sub r0, r8, r0
	adds r8, r12, #0x80000
	mla r9, r2, r3, r9
	ldr r1, [sp, #0xc]
	adc r2, r9, #0
	mov r8, r8, lsr #0x14
	orr r8, r8, r2, lsl #12
	sub r2, r7, r8
	umull r8, r7, r1, r3
	mov r1, r1, asr #0x1f
	str r2, [sp, #0x14]
	adds r2, r8, #0x80000
	mla r7, r1, r3, r7
	adc r1, r7, #0
	mov r2, r2, lsr #0x14
	orr r2, r2, r1, lsl #12
	sub r2, r6, r2
	mov r1, r5
	str r0, [sp, #0x10]
	str r2, [sp, #0x18]
	bl _s32_div_f
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5
	bl _s32_div_f
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5
	bl _s32_div_f
	ldr r12, [sp, #0x10]
	ldr r2, _02035980 ; =0x0B60B60B
	ldr r8, [sp, #0x14]
	umull r9, lr, r12, r2
	mov r3, #0xb6
	mla lr, r12, r3, lr
	mov r1, r12, asr #0x1f
	mla lr, r1, r2, lr
	adds r9, r9, #0
	adc r1, lr, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x10]
	str r1, [r4, #0x1c]
	umull r12, r1, r8, r2
	mla r1, r8, r3, r1
	mov r7, r8, asr #0x1f
	mla r1, r7, r2, r1
	adds r12, r12, #0
	adc r1, r1, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x14]
	str r1, [r4, #0x20]
	umull r7, r1, r0, r2
	mla r1, r0, r3, r1
	mov r6, r0, asr #0x1f
	mla r1, r6, r2, r1
	adds r0, r7, #0
	adc r0, r1, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [r4, #0x24]
	strh r5, [r4, #0xe]
	str r0, [sp, #0x18]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x200
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02035980: .word 0x0B60B60B
_02035984: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection14rotateStageMapEillli

	arm_func_start _ZN15CSceneDirection19setStageNodeVisibleEiPKci
_ZN15CSceneDirection19setStageNodeVisibleEiPKci: ; 0x02035988
	stmfd sp!, {r3, lr}
	add r0, r0, #0xa70
	add r12, r0, #0x3000
	mov r0, #0x28
	mla r12, r1, r0, r12
	ldrh r0, [r12, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _020359BC ; =g3DGameMap
	ldr r1, [r12, #4]
	ldr r0, [r0]
	bl _ZN10C3DGameMap14setNodeVisibleEiPKci
	ldmfd sp!, {r3, pc}
_020359BC: .word g3DGameMap
	arm_func_end _ZN15CSceneDirection19setStageNodeVisibleEiPKci

	arm_func_start FUN_020359c0
FUN_020359c0: ; 0x020359C0
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
	mov r10, r0
	mov r11, #0x28
	mov r9, #0
	add r0, r10, #0xa70
	add r8, r0, #0x3000
	mov r7, r9
	ldr r6, _02035A38 ; =g3DGameMap
	mov r4, r11
	mov r5, r11
	b _02035A2C
_020359EC:
	mla r1, r9, r5, r10
	add r0, r1, #0x3a00
	ldrh r0, [r0, #0x7a]
	tst r0, #1
	beq _02035A28
	tst r0, #0x20
	bne _02035A18
	add r1, r1, #0x3000
	ldr r0, [r6]
	ldr r1, [r1, #0xa74]
	bl _ZN10C3DGameMap10unloadSlotEi
_02035A18:
	mla r0, r9, r4, r8
	mov r1, r7
	mov r2, r11
	bl MI_CpuFill8
_02035A28:
	add r9, r9, #1
_02035A2C:
	cmp r9, #2
	blt _020359EC
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02035A38: .word g3DGameMap
	arm_func_end FUN_020359c0

	arm_func_start FUN_02035a3c
FUN_02035a3c: ; 0x02035A3C
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x34
	mov r9, r0
	ldr r4, _02035C40 ; =g3DGameMap
	mov r7, #0
	b _02035C30
_02035A54:
	add r0, r9, #0xa70
	add r1, r0, #0x3000
	mov r0, #0x28
	mla r6, r7, r0, r1
	ldr r1, [r6, #4]
	cmp r1, #0
	beq _02035C2C
	ldrh r0, [r6, #0xa]
	tst r0, #0x10
	beq _02035A98
	ldr r0, [r4]
	bl _ZN10C3DGameMap8pollLoadEi
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02035C44 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_02035A98:
	ldr r1, [r6, #4]
	ldr r0, [r4]
	bl _ZN10C3DGameMap7getSlotEi
	cmp r0, #0
	moveq r0, #0
	beq _02035AC0
	ldrb r0, [r0, #0x24]
	cmp r0, #3
	moveq r0, #1
	movne r0, #0
_02035AC0:
	cmp r0, #0
	ldrneh r0, [r6, #0xa]
	orrne r0, r0, #2
	strneh r0, [r6, #0xa]
	ldrh r0, [r6, #0xa]
	tst r0, #0x100
	beq _02035B80
	ldr r1, [r4]
	ldr r2, [r6, #4]
	add r0, sp, #0x10
	bl _ZN10C3DGameMap14getTranslationEi
	ldr r2, [sp, #0x10]
	ldr r1, [sp, #0x14]
	ldr r0, [sp, #0x18]
	str r2, [sp, #0x28]
	str r1, [sp, #0x2c]
	str r0, [sp, #0x30]
	mov r8, #0
	add r10, r9, #0x1000
	add r5, sp, #0x28
	b _02035B40
_02035B14:
	mov r0, r5
	mov r2, r5
	add r1, r6, #0x10
	bl VEC_Add
	ldrh r0, [r6, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r6, #0xc]
	beq _02035B4C
	add r8, r8, #1
_02035B40:
	ldr r0, [r10, #0x3e0]
	cmp r8, r0
	blo _02035B14
_02035B4C:
	ldr r0, [sp, #0x30]
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r6, #4]
	ldr r2, [sp, #0x28]
	ldr r3, [sp, #0x2c]
	bl _ZN10C3DGameMap14setTranslationEilll
	ldrh r0, [r6, #0xc]
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02035C48 ; =0x0000FEFF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_02035B80:
	ldrh r0, [r6, #0xa]
	tst r0, #0x200
	beq _02035C2C
	ldr r1, [r4]
	ldr r2, [r6, #4]
	add r0, sp, #4
	bl _ZN10C3DGameMap11getRotationEi
	ldr r2, [sp, #4]
	ldr r1, [sp, #8]
	ldr r0, [sp, #0xc]
	str r2, [sp, #0x1c]
	str r0, [sp, #0x24]
	str r1, [sp, #0x20]
	mov r8, #0
	add r0, r9, #0x1000
	b _02035BEC
_02035BC0:
	ldrh r1, [r6, #0xe]
	ldr r3, [sp, #0x20]
	ldr r2, [r6, #0x20]
	sub r1, r1, #1
	mov r1, r1, lsl #0x10
	add r2, r3, r2
	movs r1, r1, lsr #0x10
	str r2, [sp, #0x20]
	strh r1, [r6, #0xe]
	beq _02035BF8
	add r8, r8, #1
_02035BEC:
	ldr r1, [r0, #0x3e0]
	cmp r8, r1
	blo _02035BC0
_02035BF8:
	ldr r0, [sp, #0x24]
	ldr r2, [sp, #0x1c]
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r6, #4]
	ldr r3, [sp, #0x20]
	bl _ZN10C3DGameMap11setRotationEilll
	ldrh r0, [r6, #0xe]
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02035C4C ; =0x0000FDFF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_02035C2C:
	add r7, r7, #1
_02035C30:
	cmp r7, #2
	blt _02035A54
	add sp, sp, #0x34
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02035C40: .word g3DGameMap
_02035C44: .word 0x0000FFEF
_02035C48: .word 0x0000FEFF
_02035C4C: .word 0x0000FDFF
	arm_func_end FUN_02035a3c

	arm_func_start _ZN15CSceneDirection14findPlayerSlotEii
_ZN15CSceneDirection14findPlayerSlotEii: ; 0x02035C50
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, #0
	mov r12, #0x28
_02035C5C:
	mla r4, r5, r12, r0
	add r3, r4, #0x1000
	ldr r3, [r3, #0x570]
	add lr, r4, #0x570
	cmp r1, r3
	addeq r3, r4, #0x1500
	ldreqsh r3, [r3, #0x78]
	cmpeq r2, r3
	addeq r0, lr, #0x1000
	ldmeqfd sp!, {r3, r4, r5, pc}
	add r5, r5, #1
	cmp r5, #6
	blt _02035C5C
	mov r0, #0
	ldmfd sp!, {r3, r4, r5, pc}
	arm_func_end _ZN15CSceneDirection14findPlayerSlotEii

	arm_func_start _ZN15CSceneDirection17createPlayerModelEiii
_ZN15CSceneDirection17createPlayerModelEiii: ; 0x02035C98
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0xc
	movs r10, r1
	mov r9, r0
	mov r8, r2
	mov r7, r3
	addeq sp, sp, #0xc
	moveq r0, #0
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r6, #0
	mov r0, r10
	mov r1, r6
	bl _Z18FindActiveUnitByNoii
	movs r5, r0
	addeq sp, sp, #0xc
	moveq r0, r6
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	mov r0, r9
	mov r1, r6
	mov r2, r6
	bl _ZN15CSceneDirection14findPlayerSlotEii
	mov r4, r0
	str r10, [r4]
	mov r0, r5
	strh r8, [r4, #8]
	bl _ZN4Unit12getRawUnitIdEv
	mov r5, r0
	ldr r0, [r9]
	bl _ZN14CScreenManager15getCurSceneMainEv
	cmp r0, #0x84
	mov r0, #1
	str r0, [sp]
	str r0, [sp, #4]
	movne r6, #1
	ldr r0, _02035D60 ; =g3DGameChar
	str r6, [sp, #8]
	ldr r0, [r0]
	mov r1, r5
	mov r2, r8
	mov r3, r7
	bl FUN_0205a828
	str r0, [r4, #4]
	cmp r0, #0
	movlt r0, #0
	ldrgeh r0, [r4, #0xa]
	orrge r0, r0, #0x11
	strgeh r0, [r4, #0xa]
	ldrgesh r0, [r4, #8]
	add sp, sp, #0xc
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02035D60: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection17createPlayerModelEiii

	arm_func_start _ZN15CSceneDirection18releasePlayerModelEii
_ZN15CSceneDirection18releasePlayerModelEii: ; 0x02035D64
	stmfd sp!, {r4, lr}
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	movs r4, r0
	ldmeqfd sp!, {r4, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r4, pc}
	ldr r0, _02035DAC ; =g3DGameChar
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_0205aa80
	mov r0, r4
	mov r1, #0
	mov r2, #0x28
	bl MI_CpuFill8
	ldmfd sp!, {r4, pc}
_02035DAC: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection18releasePlayerModelEii

	arm_func_start _ZN15CSceneDirection21finishPlayerModelLoadEii
_ZN15CSceneDirection21finishPlayerModelLoadEii: ; 0x02035DB0
	stmfd sp!, {r3, lr}
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	ldmeqfd sp!, {r3, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	ldmeqfd sp!, {r3, pc}
	ldr r2, _02035DE8 ; =g3DGameChar
	ldr r1, [r0, #4]
	ldr r0, [r2]
	bl FUN_0205a9f8
	ldmfd sp!, {r3, pc}
_02035DE8: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection21finishPlayerModelLoadEii

	arm_func_start _ZN15CSceneDirection15setPlayerShadowEiii
_ZN15CSceneDirection15setPlayerShadowEiii: ; 0x02035DEC
	stmfd sp!, {r4, lr}
	mov r4, r3
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	ldmeqfd sp!, {r4, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	ldmeqfd sp!, {r4, pc}
	ldr r2, _02035E2C ; =g3DGameChar
	ldr r1, [r0, #4]
	ldr r0, [r2]
	mov r2, r4
	bl FUN_0205adf8
	ldmfd sp!, {r4, pc}
_02035E2C: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection15setPlayerShadowEiii

	arm_func_start _ZN15CSceneDirection21setPlayerShadowOffsetEiiii
_ZN15CSceneDirection21setPlayerShadowOffsetEiiii: ; 0x02035E30
	stmfd sp!, {r4, lr}
	mov r4, r3
	cmp r1, #0
	ldmeqfd sp!, {r4, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	ldmeqfd sp!, {r4, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	ldmeqfd sp!, {r4, pc}
	ldr r2, _02035E70 ; =g3DGameChar
	ldr r1, [r0, #4]
	ldr r0, [r2]
	rsb r2, r4, r4, lsl #3
	bl FUN_0205ada4
	ldmfd sp!, {r4, pc}
_02035E70: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection21setPlayerShadowOffsetEiiii

	arm_func_start _ZN15CSceneDirection12setPlayerPosEiiilllii
_ZN15CSceneDirection12setPlayerPosEiiilllii: ; 0x02035E74
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	sub sp, sp, #0x28
	ldr r5, [sp, #0x4c]
	cmp r1, #0
	mov r6, r3
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	movs r4, r0
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x28
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r7, _02035FE0 ; =g3DGameChar
	ldr r1, [r4, #4]
	ldr r0, [r7]
	mov r2, #1
	bl FUN_0205acb0
	ldr r1, [r7]
	ldr r2, [r4, #4]
	add r0, sp, #4
	bl FUN_0205afb4
	ldr r12, [sp, #4]
	ldr r7, [sp, #8]
	ldr r3, [sp, #0xc]
	ldr r2, [sp, #0x40]
	ldr r1, [sp, #0x44]
	ldr r0, [sp, #0x48]
	str r12, [sp, #0x1c]
	str r7, [sp, #0x20]
	str r3, [sp, #0x24]
	str r2, [sp, #0x10]
	str r1, [sp, #0x14]
	str r0, [sp, #0x18]
	cmp r6, #0
	beq _02035F1C
	add r1, sp, #0x10
	add r0, sp, #0x1c
	mov r2, r1
	bl VEC_Add
_02035F1C:
	ldr r0, [sp, #0x50]
	cmp r0, #0
	beq _02035F40
	add r0, sp, #0x1c
	add r1, sp, #0x10
	bl VEC_Distance
	ldr r1, [sp, #0x50]
	bl FX_Div
	mov r5, r0, asr #0xc
_02035F40:
	cmp r5, #0
	bne _02035F70
	ldr r1, [sp, #0x18]
	ldr r0, _02035FE0 ; =g3DGameChar
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x10]
	ldr r3, [sp, #0x14]
	bl FUN_0205aea0
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02035F70:
	add r0, sp, #0x10
	add r1, sp, #0x1c
	mov r2, r0
	bl VEC_Subtract
	ldr r0, [sp, #0x10]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5, lsl #0xc
	bl FX_Div
	ldr r1, [sp, #0x10]
	str r0, [sp, #0x18]
	str r1, [r4, #0x10]
	ldr r0, [sp, #0x14]
	str r0, [r4, #0x14]
	ldr r0, [sp, #0x18]
	str r0, [r4, #0x18]
	strh r5, [r4, #0xc]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x28
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02035FE0: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection12setPlayerPosEiiilllii

	arm_func_start _ZN15CSceneDirection18setPlayerRotationYEiili
_ZN15CSceneDirection18setPlayerRotationYEiili: ; 0x02035FE4
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x1c
	cmp r1, #0
	mov r5, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	movs r4, r0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	ldr r0, [sp, #0x30]
	cmp r0, #0
	bne _02036070
	ldr r0, _02036110 ; =0x0B60B60B
	mov r1, #0xb6
	umull r12, r6, r5, r0
	mla r6, r5, r1, r6
	mov r3, r5, asr #0x1f
	mla r6, r3, r0, r6
	mov r2, #0
	adds r0, r12, #0
	adc r0, r6, #0x800
	mov r3, r0, lsl #4
	ldr r1, _02036114 ; =g3DGameChar
	str r2, [sp]
	ldr r0, [r1]
	ldr r1, [r4, #4]
	mov r3, r3, lsr #0x10
	bl FUN_0205aefc
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, pc}
_02036070:
	ldr r0, _02036114 ; =g3DGameChar
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl FUN_0205b04c
	ldr lr, [sp, #8]
	mov r0, #0x1680000
	umull r3, r2, lr, r0
	mov r1, lr, asr #0x1f
	mla r2, r1, r0, r2
	adds r3, r3, #0x80000
	adc r0, r2, #0
	mov r2, r3, lsr #0x14
	ldr r6, [sp, #4]
	ldr r12, [sp, #0xc]
	orr r2, r2, r0, lsl #12
	ldr r1, [sp, #0x30]
	sub r0, r5, r2
	str r6, [sp, #0x10]
	str lr, [sp, #0x14]
	str r12, [sp, #0x18]
	bl _s32_div_f
	ldr r1, _02036110 ; =0x0B60B60B
	mov r2, #0xb6
	umull r5, r3, r0, r1
	mla r3, r0, r2, r3
	mov r0, r0, asr #0x1f
	mla r3, r0, r1, r3
	adds r0, r5, #0
	adc r0, r3, #0x800
	mov r0, r0, lsl #4
	mov r1, r0, lsr #0x10
	ldr r0, [sp, #0x30]
	str r1, [r4, #0x20]
	strh r0, [r4, #0xe]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x200
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, pc}
_02036110: .word 0x0B60B60B
_02036114: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection18setPlayerRotationYEiili

	arm_func_start _ZN15CSceneDirection24calcMotionSequenceFramesEiiiPl
_ZN15CSceneDirection24calcMotionSequenceFramesEiiiPl: ; 0x02036118
	stmfd sp!, {r4, r5, r6, r7, r8, lr}
	mov r4, r3
	cmp r1, #0
	moveq r0, #0
	ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	beq _02036144
	ldrh r1, [r0, #0xa]
	tst r1, #1
	bne _0203614C
_02036144:
	mov r0, #0
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_0203614C:
	ldr r2, _020361B4 ; =g3DGameChar
	ldr r1, [r0, #4]
	ldr r0, [r2]
	bl FUN_0205ad10
	mov r7, #0
	mov r6, r0
	mov r8, r7
	ldr r5, [sp, #0x18]
	b _020361A4
_02036170:
	ldr r1, [r5, r8, lsl #2]
	mov r0, r6
	bl FUN_ov16_020fb110
	mov r1, r0
	mov r0, r6
	bl FUN_ov16_020fb050
	ldr r3, [r0, #0x10]
	ldr r2, [r0, #0xc]
	ldr r1, [r0, #0x14]
	sub r0, r3, r2
	bl FX_Div
	add r7, r7, r0, asr #12
	add r8, r8, #1
_020361A4:
	cmp r8, r4
	blt _02036170
	mov r0, r7
	ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_020361B4: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection24calcMotionSequenceFramesEiiiPl

	arm_func_start _ZN15CSceneDirection16loadPlayerMotionEiiii
_ZN15CSceneDirection16loadPlayerMotionEiiii: ; 0x020361B8
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r3
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _02036208 ; =g3DGameChar
	ldr r1, [r4, #4]
	ldr r0, [r0]
	ldr r3, [sp, #0x10]
	mov r2, r5
	bl FUN_0205ab68
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x10
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, pc}
_02036208: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection16loadPlayerMotionEiiii

	arm_func_start _ZN15CSceneDirection22finishPlayerMotionLoadEiii
_ZN15CSceneDirection22finishPlayerMotionLoadEiii: ; 0x0203620C
	stmfd sp!, {r3, lr}
	cmp r1, #0
	ldmeqfd sp!, {r3, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	ldmeqfd sp!, {r3, pc}
	ldrh r1, [r0, #0xa]
	tst r1, #1
	ldmeqfd sp!, {r3, pc}
	ldr r2, _02036244 ; =g3DGameChar
	ldr r1, [r0, #4]
	ldr r0, [r2]
	bl FUN_0205a9f8
	ldmfd sp!, {r3, pc}
_02036244: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection22finishPlayerMotionLoadEiii

	arm_func_start _ZN15CSceneDirection14playPlayerClipEiiPKci
_ZN15CSceneDirection14playPlayerClipEiiPKci: ; 0x02036248
	stmfd sp!, {r3, r4, r5, lr}
	mov r5, r3
	cmp r1, #0
	ldmeqfd sp!, {r3, r4, r5, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	movs r4, r0
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldrh r0, [r4, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _020362AC ; =g3DGameChar
	ldr r1, [r4, #4]
	ldr r0, [r0]
	ldr r3, [sp, #0x10]
	mov r2, r5
	bl FUN_0205b0e4
	ldr r0, [sp, #0x10]
	cmp r0, #1
	ldreqh r0, [r4, #0xa]
	orreq r0, r0, #4
	streqh r0, [r4, #0xa]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #8
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, pc}
_020362AC: .word g3DGameChar
	arm_func_end _ZN15CSceneDirection14playPlayerClipEiiPKci

	arm_func_start _ZN15CSceneDirection14getPlayerFlagsEii
_ZN15CSceneDirection14getPlayerFlagsEii: ; 0x020362B0
	stmfd sp!, {r3, lr}
	cmp r1, #0
	moveq r0, #0
	ldmeqfd sp!, {r3, pc}
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	beq _020362D8
	ldrh r0, [r0, #0xa]
	tst r0, #1
	ldmnefd sp!, {r3, pc}
_020362D8:
	mov r0, #0
	ldmfd sp!, {r3, pc}
	arm_func_end _ZN15CSceneDirection14getPlayerFlagsEii

	arm_func_start FUN_020362e0
FUN_020362e0: ; 0x020362E0
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r6, #0
	add r0, r0, #0x570
	mov r9, #0x28
	add r4, r0, #0x1000
	mov r10, r6
	ldr r8, _02036344 ; =g3DGameChar
	mov r7, r9
	b _02036338
_02036304:
	mul r1, r6, r7
	ldr r0, [r4, r1]
	add r5, r4, r1
	cmp r0, #0
	beq _02036334
	ldr r0, [r8]
	ldr r1, [r5, #4]
	bl FUN_0205aa80
	mov r0, r5
	mov r1, r10
	mov r2, r9
	bl MI_CpuFill8
_02036334:
	add r6, r6, #1
_02036338:
	cmp r6, #6
	blt _02036304
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02036344: .word g3DGameChar
	arm_func_end FUN_020362e0

	arm_func_start FUN_02036348
FUN_02036348: ; 0x02036348
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x40
	mov r9, r0
	ldr r4, _0203657C ; =g3DGameChar
	mov r7, #0
	b _0203656C
_02036360:
	mov r0, #0x28
	mul r1, r7, r0
	add r0, r9, #0x570
	add r2, r0, #0x1000
	ldr r0, [r2, r1]
	add r6, r2, r1
	cmp r0, #0
	beq _02036568
	ldrh r0, [r6, #0xa]
	tst r0, #0x10
	beq _020363AC
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205ac70
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02036580 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_020363AC:
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205b264
	cmp r0, #0
	ldrneh r0, [r6, #0xa]
	orrne r0, r0, #2
	strneh r0, [r6, #0xa]
	ldrh r0, [r6, #0xa]
	tst r0, #8
	beq _020363FC
	tst r0, #4
	bne _020363FC
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205b204
	cmp r0, #0
	ldrneh r1, [r6, #0xa]
	ldrne r0, _02036584 ; =0x0000FFF7
	andne r0, r1, r0
	strneh r0, [r6, #0xa]
_020363FC:
	ldrh r0, [r6, #0xa]
	tst r0, #0x100
	beq _020364AC
	ldr r1, [r4]
	ldr r2, [r6, #4]
	add r0, sp, #0x1c
	bl FUN_0205afb4
	ldr r2, [sp, #0x1c]
	ldr r1, [sp, #0x20]
	ldr r0, [sp, #0x24]
	str r2, [sp, #0x34]
	str r1, [sp, #0x38]
	str r0, [sp, #0x3c]
	mov r8, #0
	add r10, r9, #0x1000
	add r5, sp, #0x34
	b _0203646C
_02036440:
	mov r0, r5
	mov r2, r5
	add r1, r6, #0x10
	bl VEC_Add
	ldrh r0, [r6, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r6, #0xc]
	beq _02036478
	add r8, r8, #1
_0203646C:
	ldr r0, [r10, #0x3e0]
	cmp r8, r0
	blo _02036440
_02036478:
	ldr r0, [sp, #0x3c]
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r6, #4]
	ldr r2, [sp, #0x34]
	ldr r3, [sp, #0x38]
	bl FUN_0205aea0
	ldrh r0, [r6, #0xc]
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02036588 ; =0x0000FEFF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_020364AC:
	ldrh r0, [r6, #0xa]
	tst r0, #0x200
	beq _02036568
	ldr r1, [r4]
	ldr r2, [r6, #4]
	add r0, sp, #0x10
	bl FUN_0205b04c
	ldr r2, [sp, #0x10]
	ldr r1, [sp, #0x14]
	ldr r0, [sp, #0x18]
	str r2, [sp, #0x28]
	str r0, [sp, #0x30]
	str r1, [sp, #0x2c]
	mov r8, #0
	add r0, r9, #0x1000
	b _02036518
_020364EC:
	ldrh r1, [r6, #0xe]
	ldr r3, [sp, #0x2c]
	ldr r2, [r6, #0x20]
	sub r1, r1, #1
	mov r1, r1, lsl #0x10
	add r2, r3, r2
	movs r1, r1, lsr #0x10
	str r2, [sp, #0x2c]
	strh r1, [r6, #0xe]
	beq _02036524
	add r8, r8, #1
_02036518:
	ldr r1, [r0, #0x3e0]
	cmp r8, r1
	blo _020364EC
_02036524:
	add r0, sp, #0x28
	add r3, sp, #4
	ldmia r0, {r0, r1, r2}
	stmia r3, {r0, r1, r2}
	ldr r1, [r6, #4]
	ldr r0, [r4]
	ldr r2, [sp, #0xc]
	str r2, [sp]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	bl FUN_0205aefc
	ldrh r0, [r6, #0xe]
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _0203658C ; =0x0000FDFF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_02036568:
	add r7, r7, #1
_0203656C:
	cmp r7, #6
	blt _02036360
	add sp, sp, #0x40
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_0203657C: .word g3DGameChar
_02036580: .word 0x0000FFEF
_02036584: .word 0x0000FFF7
_02036588: .word 0x0000FEFF
_0203658C: .word 0x0000FDFF
	arm_func_end FUN_02036348

	arm_func_start _ZN15CSceneDirection13loadBallModelEii
_ZN15CSceneDirection13loadBallModelEii: ; 0x02036590
	stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
	sub sp, sp, #0x104
	mov r3, #0x28
	mul r6, r1, r3
	add r0, r0, #0xf60
	add r5, sp, #4
	add r7, r0, #0x1000
	ldr r4, _020365FC ; =g3DGameMapObject
	ldr r1, _02036600 ; =0x0208FDF4
	ldr r0, [r4]
	mov r9, r2
	mov r3, r5
	add r8, r7, r6
	bl FUN_0205e674
	str r9, [r7, r6]
	mov r2, #1
	ldr r0, [r4]
	mov r1, r5
	mov r3, r2
	str r2, [sp]
	bl FUN_0205f26c
	str r0, [r8, #4]
	ldrh r0, [r8, #0xa]
	orr r0, r0, #0x11
	strh r0, [r8, #0xa]
	add sp, sp, #0x104
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
_020365FC: .word g3DGameMapObject
_02036600: .word unk_0208FDF4
	arm_func_end _ZN15CSceneDirection13loadBallModelEii

	arm_func_start _ZN15CSceneDirection11releaseBallEi
_ZN15CSceneDirection11releaseBallEi: ; 0x02036604
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0xf60
	add r0, r0, #0x1000
	mov r4, #0x28
	mla r5, r1, r4, r0
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _02036648 ; =g3DGameMapObject
	ldr r1, [r5, #4]
	ldr r0, [r0]
	bl FUN_0205f5ec
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_02036648: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection11releaseBallEi

	arm_func_start _ZN15CSceneDirection19finishBallModelLoadEi
_ZN15CSceneDirection19finishBallModelLoadEi: ; 0x0203664C
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0xf60
	add r2, r0, #0x1000
	mov r0, #0x28
	mla r5, r1, r0, r2
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _0203669C ; =g3DGameMapObject
	ldr r1, [r5, #4]
	ldr r0, [r4]
	bl FUN_0205f56c
	mov r0, #1
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r5, #4]
	mov r2, #0x3000
	mov r3, #8
	bl FUN_0205fd68
	ldmfd sp!, {r3, r4, r5, pc}
_0203669C: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection19finishBallModelLoadEi

	arm_func_start _ZN15CSceneDirection13setBallShadowEii
_ZN15CSceneDirection13setBallShadowEii: ; 0x020366A0
	stmfd sp!, {r3, lr}
	add r0, r0, #0xf60
	add r3, r0, #0x1000
	mov r0, #0x28
	mla r3, r1, r0, r3
	ldrh r0, [r3, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _020366D4 ; =g3DGameMapObject
	ldr r1, [r3, #4]
	ldr r0, [r0]
	bl FUN_0205fdf0
	ldmfd sp!, {r3, pc}
_020366D4: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection13setBallShadowEii

	arm_func_start _ZN15CSceneDirection19setBallShadowOffsetEiii
_ZN15CSceneDirection19setBallShadowOffsetEiii: ; 0x020366D8
	stmfd sp!, {r3, lr}
	add r0, r0, #0xf60
	add r3, r0, #0x1000
	mov r0, #0x28
	mla r3, r1, r0, r3
	ldrh r0, [r3, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _02036710 ; =g3DGameMapObject
	ldr r1, [r3, #4]
	ldr r0, [r0]
	add r2, r2, r2, lsl #1
	bl FUN_0205fdac
	ldmfd sp!, {r3, pc}
_02036710: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection19setBallShadowOffsetEiii

	arm_func_start _ZN15CSceneDirection10setBallPosEillli
_ZN15CSceneDirection10setBallPosEillli: ; 0x02036714
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x1c
	add r0, r0, #0xf60
	add r4, r0, #0x1000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	ldr r5, [sp, #0x3c]
	mov r7, r2
	tst r0, #1
	mov r6, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r8, _02036818 ; =g3DGameMapObject
	ldr r1, [r4, #4]
	ldr r0, [r8]
	mov r2, #1
	bl FUN_0205f9c0
	cmp r5, #0
	bne _02036788
	ldr r0, [sp, #0x38]
	mov r2, r7
	str r0, [sp]
	ldr r0, [r8]
	ldr r1, [r4, #4]
	mov r3, r6
	bl FUN_0205fa48
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02036788:
	ldr r1, [r8]
	ldr r2, [r4, #4]
	add r0, sp, #4
	bl FUN_0205fb80
	ldr r1, [sp, #8]
	ldr r0, [sp, #4]
	sub r3, r6, r1
	sub r0, r7, r0
	ldr r2, [sp, #0xc]
	ldr r1, [sp, #0x38]
	str r0, [sp, #0x10]
	sub r2, r1, r2
	str r3, [sp, #0x14]
	mov r1, r5, lsl #0xc
	str r2, [sp, #0x18]
	bl FX_Div
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5, lsl #0xc
	bl FX_Div
	ldr r2, [sp, #0x10]
	ldr r1, [sp, #0x14]
	str r2, [r4, #0x10]
	str r1, [r4, #0x14]
	str r0, [r4, #0x18]
	strh r5, [r4, #0xc]
	ldrh r1, [r4, #0xa]
	str r0, [sp, #0x18]
	orr r0, r1, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02036818: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection10setBallPosEillli

	arm_func_start _ZN15CSceneDirection14loadBallMotionEiii
_ZN15CSceneDirection14loadBallMotionEiii: ; 0x0203681C
	stmfd sp!, {r3, r4, r5, r6, lr}
	sub sp, sp, #0x104
	add r0, r0, #0xf60
	add r3, r0, #0x1000
	mov r0, #0x28
	mla r6, r1, r0, r3
	ldrh r0, [r6, #0xa]
	tst r0, #1
	addeq sp, sp, #0x104
	ldmeqfd sp!, {r3, r4, r5, r6, pc}
	add r5, sp, #4
	str r5, [sp]
	ldr r4, _02036888 ; =g3DGameMapObject
	ldr r3, [r6]
	ldr r0, [r4]
	ldr r1, _0203688C ; =0x0208FDFC
	bl FUN_0205e6c0
	ldr r0, [r4]
	ldr r1, [r6, #4]
	mov r2, r5
	mov r3, #1
	bl FUN_0205f790
	ldrh r0, [r6, #0xa]
	orr r0, r0, #0x10
	strh r0, [r6, #0xa]
	add sp, sp, #0x104
	ldmfd sp!, {r3, r4, r5, r6, pc}
_02036888: .word g3DGameMapObject
_0203688C: .word unk_0208FDFC
	arm_func_end _ZN15CSceneDirection14loadBallMotionEiii

	arm_func_start _ZN15CSceneDirection20finishBallMotionLoadEii
_ZN15CSceneDirection20finishBallMotionLoadEii: ; 0x02036890
	stmfd sp!, {r3, lr}
	add r0, r0, #0xf60
	add r2, r0, #0x1000
	mov r0, #0x28
	mla r2, r1, r0, r2
	ldrh r0, [r2, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, _020368C4 ; =g3DGameMapObject
	ldr r1, [r2, #4]
	ldr r0, [r0]
	bl FUN_0205f56c
	ldmfd sp!, {r3, pc}
_020368C4: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection20finishBallMotionLoadEii

	arm_func_start _ZN15CSceneDirection12playBallClipEiPKci
_ZN15CSceneDirection12playBallClipEiPKci: ; 0x020368C8
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0xf60
	add r12, r0, #0x1000
	mov r0, #0x28
	mla r4, r1, r0, r12
	ldrh r0, [r4, #0xa]
	mov r5, r3
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _0203691C ; =g3DGameMapObject
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_0205fc78
	cmp r5, #1
	ldreqh r0, [r4, #0xa]
	orreq r0, r0, #4
	streqh r0, [r4, #0xa]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #8
	strh r0, [r4, #0xa]
	ldmfd sp!, {r3, r4, r5, pc}
_0203691C: .word g3DGameMapObject
	arm_func_end _ZN15CSceneDirection12playBallClipEiPKci

	arm_func_start _ZN15CSceneDirection12getBallFlagsEi
_ZN15CSceneDirection12getBallFlagsEi: ; 0x02036920
	mov r2, #0x28
	mla r0, r1, r2, r0
	add r0, r0, #0x1f00
	ldrh r0, [r0, #0x6a]
	bx lr
	arm_func_end _ZN15CSceneDirection12getBallFlagsEi

	arm_func_start FUN_02036934
FUN_02036934: ; 0x02036934
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r6, #0
	add r0, r0, #0xf60
	mov r9, #0x28
	add r4, r0, #0x1000
	mov r10, r6
	ldr r8, _02036994 ; =g3DGameMapObject
	mov r7, r9
	b _02036988
_02036958:
	mla r5, r6, r7, r4
	ldrh r0, [r5, #0xa]
	tst r0, #1
	beq _02036984
	ldr r0, [r8]
	ldr r1, [r5, #4]
	bl FUN_0205f5ec
	mov r0, r5
	mov r1, r10
	mov r2, r9
	bl MI_CpuFill8
_02036984:
	add r6, r6, #1
_02036988:
	cmp r6, #4
	blt _02036958
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02036994: .word g3DGameMapObject
	arm_func_end FUN_02036934

	arm_func_start FUN_02036998
FUN_02036998: ; 0x02036998
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x20
	mov r9, r0
	ldr r4, _02036B2C ; =g3DGameMapObject
	mov r7, #0
	b _02036B1C
_020369B0:
	add r0, r9, #0xf60
	add r1, r0, #0x1000
	mov r0, #0x28
	mla r6, r7, r0, r1
	ldrh r0, [r6, #0xa]
	tst r0, #1
	beq _02036B18
	tst r0, #0x10
	beq _020369F4
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205f990
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02036B30 ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_020369F4:
	ldr r1, [r6, #4]
	mov r5, #0
	ldr r0, [r4]
	add r2, sp, #4
	str r5, [sp, #4]
	bl FUN_0205e754
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _02036A24
	ldrb r0, [r0, #0xc]
	cmp r0, #3
	moveq r5, #1
_02036A24:
	cmp r5, #0
	ldrneh r0, [r6, #0xa]
	orrne r0, r0, #2
	strneh r0, [r6, #0xa]
	ldrh r0, [r6, #0xa]
	tst r0, #8
	beq _02036A68
	tst r0, #4
	bne _02036A68
	ldr r0, [r4]
	ldr r1, [r6, #4]
	bl FUN_0205fd1c
	cmp r0, #0
	ldrneh r1, [r6, #0xa]
	ldrne r0, _02036B34 ; =0x0000FFF7
	andne r0, r1, r0
	strneh r0, [r6, #0xa]
_02036A68:
	ldrh r0, [r6, #0xa]
	tst r0, #0x100
	beq _02036B18
	ldr r1, [r4]
	ldr r2, [r6, #4]
	add r0, sp, #8
	bl FUN_0205fb80
	ldr r2, [sp, #8]
	ldr r1, [sp, #0xc]
	ldr r0, [sp, #0x10]
	str r2, [sp, #0x14]
	str r1, [sp, #0x18]
	str r0, [sp, #0x1c]
	mov r8, #0
	add r10, r9, #0x1000
	add r5, sp, #0x14
	b _02036AD8
_02036AAC:
	mov r0, r5
	mov r2, r5
	add r1, r6, #0x10
	bl VEC_Add
	ldrh r0, [r6, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r6, #0xc]
	beq _02036AE4
	add r8, r8, #1
_02036AD8:
	ldr r0, [r10, #0x3e0]
	cmp r8, r0
	blo _02036AAC
_02036AE4:
	ldr r0, [sp, #0x1c]
	str r0, [sp]
	ldr r0, [r4]
	ldr r1, [r6, #4]
	ldr r2, [sp, #0x14]
	ldr r3, [sp, #0x18]
	bl FUN_0205fa48
	ldrh r0, [r6, #0xc]
	cmp r0, #0
	ldreqh r1, [r6, #0xa]
	ldreq r0, _02036B38 ; =0x0000FEFF
	andeq r0, r1, r0
	streqh r0, [r6, #0xa]
_02036B18:
	add r7, r7, #1
_02036B1C:
	cmp r7, #4
	blt _020369B0
	add sp, sp, #0x20
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02036B2C: .word g3DGameMapObject
_02036B30: .word 0x0000FFEF
_02036B34: .word 0x0000FFF7
_02036B38: .word 0x0000FEFF
	arm_func_end FUN_02036998

	arm_func_start _ZN15CSceneDirection10loadEffectEii
_ZN15CSceneDirection10loadEffectEii: ; 0x02036B3C
	stmfd sp!, {r4, lr}
	mov r3, #0x28
	mul r3, r1, r3
	add r1, r0, #0x2000
	ldr r0, [r1, r3]
	add r4, r1, r3
	cmp r0, r2
	ldmeqfd sp!, {r4, pc}
	ldr r0, _02036B88 ; =0x02099F10
	str r2, [r4]
	ldr r0, [r0]
	mov r1, r2
	bl FUN_0205c394
	str r0, [r4, #4]
	cmp r0, #0
	ldrgeh r0, [r4, #0xa]
	orrge r0, r0, #0x11
	strgeh r0, [r4, #0xa]
	ldmfd sp!, {r4, pc}
_02036B88: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection10loadEffectEii

	arm_func_start _ZN15CSceneDirection13releaseEffectEi
_ZN15CSceneDirection13releaseEffectEi: ; 0x02036B8C
	stmfd sp!, {r3, r4, r5, lr}
	add r0, r0, #0x2000
	mov r4, #0x28
	mla r5, r1, r4, r0
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r0, _02036BCC ; =0x02099F10
	ldr r1, [r5, #4]
	ldr r0, [r0]
	bl FUN_0205c438
	mov r0, r5
	mov r2, r4
	mov r1, #0
	bl MI_CpuFill8
	ldmfd sp!, {r3, r4, r5, pc}
_02036BCC: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection13releaseEffectEi

	arm_func_start _ZN15CSceneDirection11startEffectEi
_ZN15CSceneDirection11startEffectEi: ; 0x02036BD0
	stmfd sp!, {r3, r4, r5, lr}
	add r2, r0, #0x2000
	mov r0, #0x28
	mla r5, r1, r0, r2
	ldrh r0, [r5, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, pc}
	ldr r4, _02036C10 ; =0x02099F10
	ldr r1, [r5, #4]
	ldr r0, [r4]
	bl FUN_0205c3a4
	ldr r0, [r4]
	ldr r1, [r5, #4]
	mov r2, #1
	bl FUN_0205c5b8
	ldmfd sp!, {r3, r4, r5, pc}
_02036C10: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection11startEffectEi

	arm_func_start _ZN15CSceneDirection12setEffectPosEillli
_ZN15CSceneDirection12setEffectPosEillli: ; 0x02036C14
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x1c
	add r4, r0, #0x2000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	ldr r5, [sp, #0x3c]
	mov r7, r2
	tst r0, #1
	mov r6, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r8, _02036D14 ; =0x02099F10
	ldr r1, [r4, #4]
	ldr r0, [r8]
	mov r2, #1
	bl FUN_0205c558
	cmp r5, #0
	bne _02036C84
	ldr r0, [sp, #0x38]
	mov r2, r7
	str r0, [sp]
	ldr r0, [r8]
	ldr r1, [r4, #4]
	mov r3, r6
	bl FUN_0205c5e8
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02036C84:
	ldr r1, [r8]
	ldr r2, [r4, #4]
	add r0, sp, #4
	bl FUN_0205c690
	ldr r1, [sp, #8]
	ldr r0, [sp, #4]
	sub r3, r6, r1
	sub r0, r7, r0
	ldr r2, [sp, #0xc]
	ldr r1, [sp, #0x38]
	str r0, [sp, #0x10]
	sub r2, r1, r2
	str r3, [sp, #0x14]
	mov r1, r5, lsl #0xc
	str r2, [sp, #0x18]
	bl FX_Div
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5, lsl #0xc
	bl FX_Div
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5, lsl #0xc
	bl FX_Div
	ldr r2, [sp, #0x10]
	ldr r1, [sp, #0x14]
	str r2, [r4, #0x10]
	str r1, [r4, #0x14]
	str r0, [r4, #0x18]
	strh r5, [r4, #0xc]
	ldrh r1, [r4, #0xa]
	str r0, [sp, #0x18]
	orr r0, r1, #0x100
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_02036D14: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection12setEffectPosEillli

	arm_func_start _ZN15CSceneDirection12setEffectRotEillli
_ZN15CSceneDirection12setEffectRotEillli: ; 0x02036D18
	stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x1c
	add r4, r0, #0x2000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	ldr r6, [sp, #0x40]
	ldr r5, [sp, #0x44]
	tst r0, #1
	mov r8, r2
	mov r7, r3
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
	ldr r0, _02036F48 ; =0x02099F10
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_0205c924
	tst r0, #0x4000
	subne r6, r6, #0x8000
	cmp r5, #0
	bne _02036DF0
	ldr r0, _02036F4C ; =0x0B60B60B
	mov r1, #0xb6
	umull r3, r10, r8, r0
	umull lr, r12, r7, r0
	umull r9, r5, r6, r0
	adds r3, r3, #0
	mla r10, r8, r1, r10
	mov r2, r8, asr #0x1f
	mla r10, r2, r0, r10
	adc r2, r10, #0x800
	mov r2, r2, lsl #4
	mla r12, r7, r1, r12
	mla r5, r6, r1, r5
	mov r3, r7, asr #0x1f
	mov r1, r6, asr #0x1f
	mla r12, r3, r0, r12
	adds r3, lr, #0
	adc r3, r12, #0x800
	mla r5, r1, r0, r5
	adds r0, r9, #0
	adc r0, r5, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [sp]
	ldr r0, _02036F48 ; =0x02099F10
	mov r3, r3, lsl #4
	ldr r1, [r4, #4]
	ldr r0, [r0]
	mov r2, r2, lsr #0x10
	mov r3, r3, lsr #0x10
	bl FUN_0205c620
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02036DF0:
	ldr r0, _02036F48 ; =0x02099F10
	ldr r2, [r4, #4]
	ldr r1, [r0]
	add r0, sp, #4
	bl FUN_0205c70c
	ldr r9, [sp, #4]
	mov r3, #0x1680000
	umull r0, lr, r9, r3
	mov r9, r9, asr #0x1f
	adds r0, r0, #0x80000
	mla lr, r9, r3, lr
	ldr r2, [sp, #8]
	adc lr, lr, #0
	umull r12, r9, r2, r3
	mov r2, r2, asr #0x1f
	mov r0, r0, lsr #0x14
	orr r0, r0, lr, lsl #12
	sub r0, r8, r0
	adds r8, r12, #0x80000
	mla r9, r2, r3, r9
	ldr r1, [sp, #0xc]
	adc r2, r9, #0
	mov r8, r8, lsr #0x14
	orr r8, r8, r2, lsl #12
	sub r2, r7, r8
	umull r8, r7, r1, r3
	mov r1, r1, asr #0x1f
	str r2, [sp, #0x14]
	adds r2, r8, #0x80000
	mla r7, r1, r3, r7
	adc r1, r7, #0
	mov r2, r2, lsr #0x14
	orr r2, r2, r1, lsl #12
	sub r2, r6, r2
	mov r1, r5
	str r0, [sp, #0x10]
	str r2, [sp, #0x18]
	bl _s32_div_f
	str r0, [sp, #0x10]
	ldr r0, [sp, #0x14]
	mov r1, r5
	bl _s32_div_f
	str r0, [sp, #0x14]
	ldr r0, [sp, #0x18]
	mov r1, r5
	bl _s32_div_f
	ldr r12, [sp, #0x10]
	ldr r2, _02036F4C ; =0x0B60B60B
	ldr r8, [sp, #0x14]
	umull r9, lr, r12, r2
	mov r3, #0xb6
	mla lr, r12, r3, lr
	mov r1, r12, asr #0x1f
	mla lr, r1, r2, lr
	adds r9, r9, #0
	adc r1, lr, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x10]
	str r1, [r4, #0x1c]
	umull r12, r1, r8, r2
	mla r1, r8, r3, r1
	mov r7, r8, asr #0x1f
	mla r1, r7, r2, r1
	adds r12, r12, #0
	adc r1, r1, #0x800
	mov r1, r1, lsl #4
	mov r1, r1, lsr #0x10
	str r1, [sp, #0x14]
	str r1, [r4, #0x20]
	umull r7, r1, r0, r2
	mla r1, r0, r3, r1
	mov r6, r0, asr #0x1f
	mla r1, r6, r2, r1
	adds r0, r7, #0
	adc r0, r1, #0x800
	mov r0, r0, lsl #4
	mov r0, r0, lsr #0x10
	str r0, [r4, #0x24]
	strh r5, [r4, #0xe]
	str r0, [sp, #0x18]
	ldrh r0, [r4, #0xa]
	orr r0, r0, #0x200
	strh r0, [r4, #0xa]
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
_02036F48: .word g3DGameEffect
_02036F4C: .word 0x0B60B60B
	arm_func_end _ZN15CSceneDirection12setEffectRotEillli

	arm_func_start _ZN15CSceneDirection14setEffectScaleEillli
_ZN15CSceneDirection14setEffectScaleEillli: ; 0x02036F50
	stmfd sp!, {r3, lr}
	add r12, r0, #0x2000
	mov r0, #0x28
	mla r12, r1, r0, r12
	ldrh r0, [r12, #0xa]
	tst r0, #1
	ldmeqfd sp!, {r3, pc}
	ldr r0, [sp, #0xc]
	cmp r0, #0
	ldmnefd sp!, {r3, pc}
	ldr r1, [sp, #8]
	ldr r0, _02036F94 ; =0x02099F10
	str r1, [sp]
	ldr r0, [r0]
	ldr r1, [r12, #4]
	bl FUN_0205c658
	ldmfd sp!, {r3, pc}
_02036F94: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection14setEffectScaleEillli

	arm_func_start _ZN15CSceneDirection14playEffectClipEiPKci
_ZN15CSceneDirection14playEffectClipEiPKci: ; 0x02036F98
	stmfd sp!, {r3, r4, r5, r6, r7, lr}
	add r4, r0, #0x2000
	mov r0, #0x28
	mla r5, r1, r0, r4
	ldrh r0, [r5, #0xa]
	mov r7, r2
	mov r6, r3
	tst r0, #1
	ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
	ldr r4, _02037004 ; =0x02099F10
	ldr r1, [r5, #4]
	ldr r0, [r4]
	mov r2, #1
	bl FUN_0205c558
	ldr r0, [r4]
	ldr r1, [r5, #4]
	mov r2, r7
	mov r3, r6
	bl FUN_0205c788
	cmp r6, #1
	ldreqh r0, [r5, #0xa]
	orreq r0, r0, #4
	streqh r0, [r5, #0xa]
	ldrh r0, [r5, #0xa]
	orr r0, r0, #8
	strh r0, [r5, #0xa]
	ldmfd sp!, {r3, r4, r5, r6, r7, pc}
_02037004: .word g3DGameEffect
	arm_func_end _ZN15CSceneDirection14playEffectClipEiPKci

	arm_func_start _ZN15CSceneDirection13setEffectModeEiiiibb
_ZN15CSceneDirection13setEffectModeEiiiibb: ; 0x02037008
	stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
	sub sp, sp, #0x1c
	mov r5, r0
	add r4, r5, #0x2000
	mov r0, #0x28
	mla r4, r1, r0, r4
	ldrh r0, [r4, #0xa]
	mov r8, r2
	mov r7, r3
	tst r0, #1
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r6, _0203714C ; =0x02099F10
	ldr r1, [r4, #4]
	ldr r0, [r6]
	bl FUN_0205c5b8
	ldrb r3, [sp, #0x3c]
	ldr r0, [r6]
	ldr r1, [r4, #4]
	mov r2, #0x2000
	bl FUN_0205c86c
	ldrb r3, [sp, #0x40]
	ldr r0, [r6]
	ldr r1, [r4, #4]
	mov r2, #0x4000
	bl FUN_0205c86c
	cmp r8, #4
	addls pc, pc, r8, lsl #2
	b _020370F4
_0203707C: ; jump table
	b _020370F4 ; case 0
	b _020370F4 ; case 1
	b _020370F4 ; case 2
	b _02037090 ; case 3
	b _020370F4 ; case 4
_02037090:
	ldr r0, _02037150 ; 0x02099EF0
	ldr r0, [r0]
	cmp r0, #0
	beq _020370AC
	bl _ZN9CUtilGame17isMatchHudVisibleEv
	cmp r0, #0
	bne _020370CC
_020370AC:
	ldr r2, [sp, #0x38]
	mov r0, r5
	mov r1, r7
	bl _ZN15CSceneDirection14findPlayerSlotEii
	cmp r0, #0
	beq _020370F4
	ldr r2, [r0, #4]
	b _020370E4
_020370CC:
	mov r0, r7
	mov r1, #0
	bl _Z18FindActiveUnitByNoii
	cmp r0, #0
	beq _020370F4
	ldrsh r2, [r0, #0x94]
_020370E4:
	ldr r0, _0203714C ; =0x02099F10
	ldr r1, [r4, #4]
	ldr r0, [r0]
	bl FUN_0205c82c
_020370F4:
	ldrb r0, [sp, #0x40]
	cmp r0, #0
	addeq sp, sp, #0x1c
	ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
	ldr r5, _0203714C ; =0x02099F10
	ldr r2, [r4, #4]
	ldr r1, [r5]
	add r0, sp, #4
	bl FUN_0205c70c
	ldr r0, [sp, #0xc]
	ldr r2, [sp, #4]
	ldr r3, [sp, #8]
	sub r6, r0, #0x8000
	str r6, [sp]
	ldr r0, [r5]
	ldr r1, [r4, #4]
	str r2, [sp, #0x10]
	str r3, [sp, #0x14]
	str r6, [sp, #0x18]
	bl FUN_0205c620
	add sp, sp, #0x1c
	ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
_0203714C: .word g3DGameEffect
_02037150: .word gUtilGame
	arm_func_end _ZN15CSceneDirection13setEffectModeEiiiibb

	arm_func_start _ZN15CSceneDirection14getEffectFlagsEi
_ZN15CSceneDirection14getEffectFlagsEi: ; 0x02037154
	mov r2, #0x28
	mla r0, r1, r2, r0
	add r0, r0, #0x2000
	ldrh r0, [r0, #0xa]
	tst r0, #1
	moveq r0, #0
	bx lr
	arm_func_end _ZN15CSceneDirection14getEffectFlagsEi

	arm_func_start FUN_02037170
FUN_02037170: ; 0x02037170
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	mov r10, #0
	mov r6, #0x28
	add r8, r0, #0x2000
	mov r7, r10
	ldr r5, _020371C8 ; =0x02099F10
	mov r4, r6
	b _020371BC
_02037190:
	mla r9, r10, r4, r8
	ldr r1, [r9, #4]
	cmp r1, #0
	blt _020371B8
	ldr r0, [r5]
	bl FUN_0205c438
	mov r0, r9
	mov r1, r7
	mov r2, r6
	bl MI_CpuFill8
_020371B8:
	add r10, r10, #1
_020371BC:
	cmp r10, #4
	blt _02037190
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_020371C8: .word g3DGameEffect
	arm_func_end FUN_02037170

	arm_func_start FUN_020371cc
FUN_020371cc: ; 0x020371CC
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
	sub sp, sp, #0x38
	mov r8, r0
	add r0, r8, #0x1000
	ldr r5, [r0, #0x3e0]
	ldr r9, _02037428 ; =0x02099F10
	mov r6, #0
	b _02037418
_020371EC:
	add r1, r8, #0x2000
	mov r0, #0x28
	mla r4, r6, r0, r1
	ldrh r0, [r4, #0xa]
	tst r0, #1
	beq _02037414
	tst r0, #0x10
	beq _02037250
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_0205c4bc
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _0203742C ; =0x0000FFEF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_0205c4bc
	cmn r0, #1
	ldreqh r1, [r4, #0xa]
	ldreq r0, _02037430 ; =0x0000FFEE
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
	beq _02037414
_02037250:
	ldr r1, [r4, #4]
	mov r7, #0
	ldr r0, [r9]
	add r2, sp, #4
	str r7, [sp, #4]
	bl FUN_0205b564
	ldr r0, [sp, #4]
	cmp r0, #0
	beq _02037280
	ldrb r0, [r0, #0xb]
	cmp r0, #3
	moveq r7, #1
_02037280:
	cmp r7, #0
	ldrneh r0, [r4, #0xa]
	orrne r0, r0, #2
	strneh r0, [r4, #0xa]
	ldrh r0, [r4, #0xa]
	tst r0, #8
	beq _020372C4
	tst r0, #4
	bne _020372C4
	ldr r0, [r9]
	ldr r1, [r4, #4]
	bl FUN_0205c7f8
	cmp r0, #0
	ldrneh r1, [r4, #0xa]
	ldrne r0, _02037434 ; =0x0000FFF7
	andne r0, r1, r0
	strneh r0, [r4, #0xa]
_020372C4:
	ldrh r0, [r4, #0xa]
	tst r0, #0x100
	beq _0203736C
	ldr r1, [r9]
	ldr r2, [r4, #4]
	add r0, sp, #0x14
	bl FUN_0205c690
	ldr r2, [sp, #0x14]
	ldr r1, [sp, #0x18]
	ldr r0, [sp, #0x1c]
	str r2, [sp, #0x2c]
	str r1, [sp, #0x30]
	str r0, [sp, #0x34]
	mov r7, #0
	add r10, sp, #0x2c
	b _02037330
_02037304:
	mov r0, r10
	mov r2, r10
	add r1, r4, #0x10
	bl VEC_Add
	ldrh r0, [r4, #0xc]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0xc]
	beq _02037338
	add r7, r7, #1
_02037330:
	cmp r7, r5
	blo _02037304
_02037338:
	ldr r0, [sp, #0x34]
	str r0, [sp]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x2c]
	ldr r3, [sp, #0x30]
	bl FUN_0205c5e8
	ldrh r0, [r4, #0xc]
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _02037438 ; =0x0000FEFF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_0203736C:
	ldrh r0, [r4, #0xa]
	tst r0, #0x200
	beq _02037414
	ldr r1, [r9]
	ldr r2, [r4, #4]
	add r0, sp, #8
	bl FUN_0205c70c
	ldr r2, [sp, #8]
	ldr r1, [sp, #0xc]
	ldr r0, [sp, #0x10]
	str r2, [sp, #0x20]
	str r1, [sp, #0x24]
	str r0, [sp, #0x28]
	mov r7, #0
	add r10, sp, #0x20
	b _020373D8
_020373AC:
	mov r0, r10
	mov r2, r10
	add r1, r4, #0x1c
	bl VEC_Add
	ldrh r0, [r4, #0xe]
	sub r0, r0, #1
	mov r0, r0, lsl #0x10
	movs r0, r0, lsr #0x10
	strh r0, [r4, #0xe]
	beq _020373E0
	add r7, r7, #1
_020373D8:
	cmp r7, r5
	blo _020373AC
_020373E0:
	ldr r0, [sp, #0x28]
	str r0, [sp]
	ldr r0, [r9]
	ldr r1, [r4, #4]
	ldr r2, [sp, #0x20]
	ldr r3, [sp, #0x24]
	bl FUN_0205c620
	ldrh r0, [r4, #0xe]
	cmp r0, #0
	ldreqh r1, [r4, #0xa]
	ldreq r0, _0203743C ; =0x0000FDFF
	andeq r0, r1, r0
	streqh r0, [r4, #0xa]
_02037414:
	add r6, r6, #1
_02037418:
	cmp r6, #6
	blt _020371EC
	add sp, sp, #0x38
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_02037428: .word g3DGameEffect
_0203742C: .word 0x0000FFEF
_02037430: .word 0x0000FFEE
_02037434: .word 0x0000FFF7
_02037438: .word 0x0000FEFF
_0203743C: .word 0x0000FDFF
	arm_func_end FUN_020371cc

	arm_func_start _ZN15CSceneDirection12loadSprite3DEiPKci
_ZN15CSceneDirection12loadSprite3DEiPKci: ; 0x02037440
	stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
	sub sp, sp, #0x10c
	add r0, r0, #0xf0
	add r4, r0, #0x2000
	mov r0, #0x3c
	mla r8, r1, r0, r4
	add r11, sp, #0xc
	ldr r1, _02037504 ; =0x0208FE00
	mov r0, r11
	mov r10, r2
	mov r9, r3
	bl STD_TSPrintf
	ldr r5, _02037508 ; =0x0209A200
	ldr r4, _0203750C ; =g3DSpriteCtrl
	ldr r2, [r5, #0x24]
	ldr r0, [r4]
	mov r7, #1
	str r7, [sp]
	mov r6, #0
	str r6, [sp, #4]
	add r0, r0, #4
	mov r1, #2
	mov r3, r11
	str r6, [sp, #8]
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	str r0, [r8, #4]
	ldr r1, _02037510 ; =0x0208FE08
	mov r2, r10
	mov r0, r11
	bl STD_TSPrintf
	ldr r0, [r4]
	ldr r2, [r5, #0x24]
	mov r3, r11
	str r7, [sp]
	str r6, [sp, #4]
	add r0, r0, #4
	str r6, [sp, #8]
	mov r1, #3
	bl _ZN10C3DSprFile15loadFromArchiveEiiPKciiPv
	str r0, [r8, #8]
	ldrh r0, [r8, #0xe]
	cmp r9, #2
	orr r0, r0, #5
	strh r0, [r8, #0xe]
	ldreqh r0, [r8, #0xe]
	orreq r0, r0, #0x40
	streqh r0, [r8, #0xe]
	add sp, sp, #0x10c
	ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
_02037504: .word unk_0208FE00
_02037508: .word gSceneArchives
_0203750C: .word g3DSpriteCtrl
_02037510: .word unk_0208FE08
	arm_func_end _ZN15CSceneDirection12loadSprite3DEiPKci
