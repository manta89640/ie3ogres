// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern "C" {
void _Z10IsUserTeami(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14GetUserTeamIdxv(void);
void _Z16AngleToDirectiont(void);
void _Z17GetScriptUnitRefAPvi(void);
void _Z17GetScriptUnitRefBPvi(void);
void _Z18FindActiveUnitByNoti(void);
void _Z18GetOpponentTeamIdxv(void);
void _Z18SceneDirCameraPanAPviii(void);
void _Z18SceneDirCameraPanBPviii(void);
void _Z18SceneDirCameraPanCPviii(void);
void _Z18SceneDirCameraPanDPvi(void);
void _Z19SceneDirCameraMoveAPviii(void);
void _Z19SceneDirCameraMoveBPviii(void);
void _Z19SceneDirCameraResetPv(void);
void _Z19SceneDirCameraShakePvii(void);
void _Z19SceneDirCameraZoomAPvii(void);
void _Z19SceneDirCameraZoomBPvii(void);
void _Z19SetScriptMatchParamPvii(void);
void _Z20ClearFieldEffectListPv(void);
void _Z20PlayFieldEffectAtPosPviii(void);
void _Z20SceneDirIsCameraBusyPv(void);
void _Z20SceneDirPlayCutscenePvii(void);
void _Z21GetUnitPitchSideByIdxi(void);
void _Z21SceneDirCameraEffectAPvii(void);
void _Z21SceneDirCameraEffectBPvii(void);
void _Z21SceneDirCameraEffectCPvii(void);
void _Z21SceneDirCameraEffectDPvii(void);
void _Z21SceneDirCameraEffectEPvii(void);
void _Z21SceneDirCameraEffectFPvii(void);
void _Z21SceneDirCameraPresetAPviii(void);
void _Z21SceneDirCameraPresetBPvi(void);
void _Z21SceneDirCameraPresetCPvii(void);
void _Z21SceneDirCameraPresetDPvi(void);
void _Z21SceneDirCameraTargetAPvi(void);
void _Z21SceneDirCameraTargetBPvii(void);
void _Z21SceneDirCameraTargetCPvi(void);
void _Z21SceneDirCameraTargetDPvi(void);
void _Z21SceneDirCameraTargetEPvi(void);
void _Z21SceneDirGetCameraCtrlv(void);
void _Z21SceneDirTriggerEffectPvi(void);
void _Z23SceneDirCameraApplyMovePv(void);
void _Z23SceneDirCameraFocusUnitPvi(void);
void _Z25CheckUnitHasCommandOfTypeP4Uniti(void);
void _Z25FindActiveUnitByScriptArgPvi(void);
void _Z25SetFieldSpriteOverlayFlagPvi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink17getTacticsCmdInfoEm(void);
void _ZN11CLogicThink17updateUnitStaminaEP4Unit(void);
void _ZN11CLogicThink20getMatchRuleFlag26C8Ev(void);
void _ZN11ShootRecord14setKeeperPowerEi(void);
void _ZN11ShootRecord15setShooterPowerEi(void);
void _ZN13STacticsState10getTeamIdxEv(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN14C3DFieldSprite15setDisplayFlagsEi(void);
void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit14clearWaypointsEv(void);
void _ZN4Unit14getPositionIdxEi(void);
void _ZN4Unit16getCommandSlotIdEi(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN4Unit19getCommandSlotCountEv(void);
void _ZN4Unit9getUnitIdEv(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState14setShootFlag40Ei(void);
void _ZN9CUtilGame11getTeamUnitEii(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence(void);
void _ZN9CUtilGame15setMatchFlag3B4Eh(void);
void _ZN9CUtilGame15setMatchFlag3B6Eh(void);
void _ZN9CUtilGame16allocShootRecordEv(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame17addTeamMatchFlagsEit(void);
void _ZN9CUtilGame17getSetPieceStateAEv(void);
void _ZN9CUtilGame17getSetPieceStateBEv(void);
void _ZN9CUtilGame17getSetPieceStateCEv(void);
void _ZN9CUtilGame17isMatchHudVisibleEv(void);
void _ZN9CUtilGame17setMatchHudActiveEi(void);
void _ZN9CUtilGame17setMatchTimeScaleEl(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18giveBallToUnitByNoEt(void);
void _ZN9CUtilGame18isMiniBattleActiveEv(void);
void _ZN9CUtilGame18launchGoalKickBallEv(void);
void _ZN9CUtilGame18setTacticsUiHiddenEi(void);
void _ZN9CUtilGame19getUnitFieldPosXPctEt(void);
void _ZN9CUtilGame19getUnitFieldPosYPctEt(void);
void _ZN9CUtilGame19setUnitFieldPosByNoEtll(void);
void _ZN9CUtilGame20getUnitFieldPosByIdxEii(void);
void _ZN9CUtilGame20removeTeamMatchFlagsEit(void);
void _ZN9CUtilGame20setFieldScrollBoundsEiiii(void);
void _ZN9CUtilGame20setUnitIdleMotionDirEii(void);
void _ZN9CUtilGame21calcSegmentPointCrossEPKlPK8FieldPos(void);
void _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit(void);
void _ZN9CUtilGame21getActiveTacticsStateEv(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21selectCpuShootCommandEiPi(void);
void _ZN9CUtilGame21setSlowMoTimerSecondsEi(void);
void _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii(void);
void _ZN9CUtilGame22isBallBounceableGroundEi(void);
void _ZN9CUtilGame22setUnitActionParamByNoEti(void);
void _ZN9CUtilGame22setUnitFieldPosPercentEtii(void);
void _ZN9CUtilGame22updateMatchCameraFocusEv(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame24getActiveAntiShootRecordEv(void);
void _ZN9CUtilGame24getAntiShootRecordBeforeEi(void);
void _ZN9CUtilGame24updateMatchCameraOffsetAEv(void);
void _ZN9CUtilGame24updateMatchCameraOffsetCEv(void);
void _ZN9CUtilGame25getCurrentAntiShootRecordEv(void);
void _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii(void);
void _ZN9CUtilGame28getRelativeDirectionToActionEP18SUnitFieldPresencePKh(void);
void _fadd(void);
void _ffix(void);
void _fflt(void);
void _fsub(void);
extern u8 gGameData[];
extern u8 gRpgWorld[];
extern u8 gWirelessUtil[];
}

#ifdef NONMATCHING
extern "C" void _Z21ScriptCondUnitOnPitchP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z21ScriptCondUnitOnPitchP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r2, #1
    ldrsb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r6, #0xb]
    str r0, [r6, #4]
    ldr r0, [r1]
    mov r1, r4
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrsh r0, [r0, #0x1c]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z21ScriptCondUnitOnPitchP18CSceneScriptThreadP12SScriptEvent__0215B684
    bl _ZN4Unit12getRawUnitIdEv
    mov r4, r0
L__Z21ScriptCondUnitOnPitchP18CSceneScriptThreadP12SScriptEvent__0215B684:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r8, r0
    mov r6, r2
    mov r4, #0
    mov r7, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r7, #0xb]
    mov r5, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r2, [r7, #0xb]
    strb r5, [r7, #0xa]
    str r0, [r7, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    beq L__Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent__0215B714
    ldrb r0, [r0, #0xf]
    tst r0, #0x20
    moveq r5, r4
    mov r4, r5
L__Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent__0215B714:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame24getActiveAntiShootRecordEv
    ldrb r1, [r0, #0x2e]
    cmp r1, #0
    movne r4, #2
    bne L__Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent__0215B73C
    ldrb r0, [r0, #0x2f]
    cmp r0, #0
    movne r4, #3
L__Z27ScriptCondShootRecordActiveP18CSceneScriptThreadP12SScriptEvent__0215B73C:
    cmp r6, #0
    strne r4, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondBallOwnerUnitNoP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondBallOwnerUnitNoP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    beq L__Z25ScriptCondBallOwnerUnitNoP18CSceneScriptThreadP12SScriptEvent__0215B7D4
    ldrsb r0, [r0, #0xc]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z25ScriptCondBallOwnerUnitNoP18CSceneScriptThreadP12SScriptEvent__0215B7D4
    bl _ZN4Unit12getRawUnitIdEv
    mov r4, r0
L__Z25ScriptCondBallOwnerUnitNoP18CSceneScriptThreadP12SScriptEvent__0215B7D4:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEventPacketFlagAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEventPacketFlagAP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z26ScriptCondEventPacketFlagAP18CSceneScriptThreadP12SScriptEvent__0215B88C
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrneb r0, [r0, #0xe]
    subne r6, r0, #1
L__Z26ScriptCondEventPacketFlagAP18CSceneScriptThreadP12SScriptEvent__0215B88C:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent__0215B944
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrnesh r6, [r0, #8]
    b L__Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent__0215B948
L__Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent__0215B944:
    ldr r6, =0x000001F1
L__Z26ScriptCondEventPacketFlagBP18CSceneScriptThreadP12SScriptEvent__0215B948:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent__0215BA10
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    beq L__Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent__0215BA10
    ldrsh r1, [r0, #8]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r6, [r0, #8]
L__Z25ScriptCondLastCommandInfoP18CSceneScriptThreadP12SScriptEvent__0215BA10:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEventPacketFlagCP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEventPacketFlagCP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z26ScriptCondEventPacketFlagCP18CSceneScriptThreadP12SScriptEvent__0215BAC8
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrneb r6, [r0, #0x12]
L__Z26ScriptCondEventPacketFlagCP18CSceneScriptThreadP12SScriptEvent__0215BAC8:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent__0215BB80
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrneb r6, [r0, #0x11]
    b L__Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent__0215BB84
L__Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent__0215BB80:
    mov r6, #2
L__Z26ScriptCondEventPacketFlagDP18CSceneScriptThreadP12SScriptEvent__0215BB84:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCondShootResultAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCondShootResultAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrneb r4, [r0, #0x12]
    cmp r5, #0
    mov r0, #1
    strne r4, [r5]
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCondShootResultBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCondShootResultBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrneb r4, [r0, #0x13]
    cmp r5, #0
    mov r0, #1
    strne r4, [r5]
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r1, [r0, #0x25]
    ldr r5, =gUtilGame
    mov r6, #0
    cmp r1, #0
    cmpne r1, #0xf
    ldreqb r1, [r0, #0x26]
    ldr r0, [r5]
    bl _ZN9CUtilGame22isBallBounceableGroundEi
    cmp r0, #0
    beq L__Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent__0215BD3C
    ldr r0, [r5]
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    cmp r0, #0
    ldrnesh r6, [r0, #0xa]
    b L__Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent__0215BD40
L__Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent__0215BD3C:
    mov r6, #0x1e
L__Z26ScriptCondEventPacketFlagEP18CSceneScriptThreadP12SScriptEvent__0215BD40:
    cmp r4, #0
    strne r6, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r6, #0xb]
    str r0, [r6, #4]
    strb r1, [r6, #0xa]
    add r0, r2, #1
    strb r0, [r6, #0xb]
    ldr r0, [sp, #4]
    cmp r0, #1
    bne L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDBC
    bl _Z14GetUserTeamIdxv
    b L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDC4
L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDBC:
    bl _Z14GetUserTeamIdxv
    eor r0, r0, #1
L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDC4:
    str r0, [sp, #4]
    ldr r0, [sp]
    cmp r0, #0
    beq L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDEC
    ldr r0, =gUtilGame
    ldr r1, [sp, #4]
    ldr r0, [r0]
    ldr r2, [sp, #8]
    bl _ZN9CUtilGame17addTeamMatchFlagsEit
    b L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BE00
L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BDEC:
    ldr r0, =gUtilGame
    ldr r1, [sp, #4]
    ldr r0, [r0]
    ldr r2, [sp, #8]
    bl _ZN9CUtilGame20removeTeamMatchFlagsEit
L__Z25ScriptCondTeamGoalHistoryP18CSceneScriptThreadP12SScriptEvent__0215BE00:
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x13c
    add r4, sp, #0xbc
    mov r7, r0
    mov r9, r2
    mov r6, #0
    mov r5, r1
    mov r0, r4
    mov r1, r6
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r5
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    mov r4, #1
    strb r4, [r5, #0xa]
    add r1, r1, #1
    strb r1, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [sp, #0xbc]
    mov r1, r6
    bl _Z18FindActiveUnitByNoti
    movs r5, r0
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF7C
    mov r7, r6
    bl _Z14GetUnitTeamIdxP4Unit
    mov r8, r0
    mov r0, r5
    bl _Z14GetUnitTeamIdxP4Unit
    bl _Z10IsUserTeami
    cmp r0, #0
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEC8
    ldr r0, [sp, #0xc4]
    cmp r0, #1
    moveq r7, #0x20000
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEF0
    cmp r0, #2
    bne L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEF0
    cmp r8, #0
    mov r7, #0x10000
    b L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEE8
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEC8:
    ldr r0, [sp, #0xc4]
    cmp r0, #1
    moveq r7, #0x10000
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEF0
    cmp r0, #2
    bne L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEF0
    cmp r8, #0
    mov r7, #0x20000
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEE8:
    movne r4, r6
    mov r8, r4
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BEF0:
    ldr r0, [sp, #0xc8]
    ldr r10, =gUtilGame
    cmp r0, #1
    mov r6, #0
    orr r7, r7, #0x40000
    ldrsh r1, [r5, #0x94]
    ldr r0, [r10]
    mov r2, r6
    orrne r7, r7, #0x10
    bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
    add r1, sp, #0xc
    stmia sp, {r1, r7}
    str r5, [sp, #8]
    ldr r2, [sp, #0xc0]
    add r4, sp, #0x64
    mov r1, r0
    ldr r0, [r10]
    mov r3, r4
    add r2, r2, #2
    bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
    ldr r0, [sp, #0xc0]
    ldr r0, [r4, r0, lsl #2]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF58
    b L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF74
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF58:
    tst r7, #0x10
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF7C
    ldr r0, [r10]
    mov r1, r8
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    cmp r0, #0
    beq L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF7C
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF74:
    bl _ZN4Unit12getRawUnitIdEv
    mov r6, r0
L__Z28ScriptCondUnitPossessionSideP18CSceneScriptThreadP12SScriptEvent__0215BF7C:
    cmp r9, #0
    strne r6, [r9]
    mov r0, #1
    add sp, sp, #0x13c
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x13c
    add r5, sp, #0xbc
    mov r8, r0
    mov r7, r2
    mov r4, #0
    mov r6, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r5, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r5, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    cmp r4, #0
    bne L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C01C
    ldr r9, =gLogicThink
    mov r6, r4
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215BFF8:
    mov r0, r9
    mov r1, r6
    mov r2, r5
    bl _Z19SetScriptMatchParamPvii
    mov r1, r6
    bl _Z18FindActiveUnitByNoti
    movs r4, r0
    add r5, r5, #1
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215BFF8
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C01C:
    mov r0, r8
    mov r1, r4
    mov r5, #0
    bl _Z17GetScriptUnitRefAPvi
    cmp r0, #0
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C050
    ldr r0, [sp, #0xc0]
    cmp r0, #1
    moveq r5, #0x20000
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C068
    cmp r0, #2
    moveq r5, #0x10000
    b L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C068
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C050:
    ldr r0, [sp, #0xc0]
    cmp r0, #1
    moveq r5, #0x10000
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C068
    cmp r0, #2
    moveq r5, #0x20000
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C068:
    ldr r0, [sp, #0xc4]
    ldr r8, =gUtilGame
    cmp r0, #1
    mov r6, #0
    ldr r0, [r8]
    mov r1, r6
    orrne r5, r5, #0x10
    bl _ZN9CUtilGame18getEventPacketDataEi
    add r1, sp, #0xc
    stmia sp, {r1, r5}
    str r4, [sp, #8]
    ldr r2, [sp, #0xbc]
    add r9, sp, #0x64
    mov r1, r0
    ldr r0, [r8]
    mov r3, r9
    add r2, r2, #1
    bl _ZN9CUtilGame21findNearestUnitsToPosEP8FieldPosiPiPlmP4Unit
    ldr r0, [sp, #0xbc]
    ldr r0, [r9, r0, lsl #2]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0C8
    b L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0EC
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0C8:
    tst r5, #0x10
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0F4
    mov r0, r4
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    ldr r0, [r8]
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    cmp r0, #0
    beq L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0F4
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0EC:
    bl _ZN4Unit12getRawUnitIdEv
    mov r6, r0
L__Z27ScriptCmdSetUnitScriptStateP18CSceneScriptThreadP12SScriptEvent__0215C0F4:
    cmp r7, #0
    strne r6, [r7]
    mov r0, #1
    add sp, sp, #0x13c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x80
    add r8, sp, #0
    mov r9, r0
    mov r7, r2
    mov r4, #0
    mov r5, r1
    mov r0, r8
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r9
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    mov r0, r9
    add r1, r1, #1
    strb r1, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    ldr r1, [sp]
    bl _Z25FindActiveUnitByScriptArgPvi
    ldr r1, =gUtilGame
    mov r5, r0
    ldr r0, [r1]
    mov r1, r4
    bl _ZN9CUtilGame18getEventPacketDataEi
    mov r1, r4
    mov r4, r0
    ldr r0, [sp]
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    ldrneb r6, [r5, #0x1a]
    cmp r0, #0
    beq L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C1E4
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    beq L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C1E4
    ldrb r0, [r5, #0x1d]
    cmp r0, #7
    bne L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C1E4
    ldrb r0, [r5, #0x1a]
    cmp r0, #1
    cmpne r0, #7
    moveq r0, #0
    streqb r0, [r5, #0x1a]
    ldrb r0, [r5, #0x1a]
    cmp r0, #3
    cmpne r0, #5
    moveq r0, #4
    streqb r0, [r5, #0x1a]
L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C1E4:
    ldr r0, =gUtilGame
    mov r1, r5
    ldr r0, [r0]
    mov r2, r4
    bl _ZN9CUtilGame28getRelativeDirectionToActionEP18SUnitFieldPresencePKh
    cmp r5, #0
    ldr r4, =gUtilGame
    strneb r6, [r5, #0x1a]
    add r8, r0, #1
    ldr r0, [r4]
    cmp r0, #0
    beq L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C24C
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C24C
    ldr r0, [r4]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C24C
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    addeq r0, r8, #4
    moveq r1, r0, lsr #0x1f
    rsbeq r0, r1, r0, lsl #29
    addeq r8, r1, r0, ror #29
L__Z28ScriptCmdCheckUnitActiveSideP18CSceneScriptThreadP12SScriptEvent__0215C24C:
    cmp r7, #0
    strne r8, [r7]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    str r0, [r6, #4]
    ldrsb r2, [r6, #0xb]
    strb r1, [r6, #0xa]
    mov r0, r7
    add r1, r2, #1
    strb r1, [r6, #0xb]
    ldr r1, [sp]
    bl _Z25FindActiveUnitByScriptArgPvi
    cmp r0, #0
    ldrneb r0, [r0, #0x1a]
    ldr r6, =gUtilGame
    addne r4, r0, #1
    ldr r0, [r6]
    cmp r0, #0
    beq L__Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent__0215C318
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent__0215C318
    ldr r0, [r6]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent__0215C318
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    addeq r0, r4, #4
    moveq r1, r0, lsr #0x1f
    rsbeq r0, r1, r0, lsl #29
    addeq r4, r1, r0, ror #29
L__Z23ScriptCmdCheckUnitByArgP18CSceneScriptThreadP12SScriptEvent__0215C318:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdSetUnitPosAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdSetUnitPosAP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    str r0, [r6, #4]
    ldrsb r2, [r6, #0xb]
    strb r1, [r6, #0xa]
    mov r0, r7
    add r1, r2, #1
    strb r1, [r6, #0xb]
    ldr r1, [sp]
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r4
    str r0, [sp]
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z20ScriptCmdSetUnitPosAP18CSceneScriptThreadP12SScriptEvent__0215C3B0
    mov r1, r4
    bl _ZN4Unit14getPositionIdxEi
    mov r4, r0
L__Z20ScriptCmdSetUnitPosAP18CSceneScriptThreadP12SScriptEvent__0215C3B0:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    str r0, [r6, #4]
    ldrsb r2, [r6, #0xb]
    strb r1, [r6, #0xa]
    mov r0, r7
    add r1, r2, #1
    strb r1, [r6, #0xb]
    ldr r1, [sp]
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r4
    str r0, [sp]
    bl _Z18FindActiveUnitByNoti
    ldr r1, =gUtilGame
    mov r6, r0
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent__0215C460
    mov r1, r6
    bl _ZN9CUtilGame18isMiniBattleActiveEv
    cmp r0, #0
    bne L__Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent__0215C460
    mov r0, r6
    bl _ZN4Unit12isGoalkeeperEv
    mov r4, r0
L__Z20ScriptCmdSetUnitPosBP18CSceneScriptThreadP12SScriptEvent__0215C460:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdSetUnitDirAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdSetUnitDirAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x88
    add r5, sp, #8
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r6, #0xb]
    str r0, [r6, #4]
    strb r1, [r6, #0xa]
    add r0, r2, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp, #8]
    mov r0, r7
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r0
    ldr r5, =gUtilGame
    str r1, [sp, #8]
    ldr r0, [r5]
    bl _ZN9CUtilGame19getUnitFieldPosXPctEt
    str r0, [sp, #4]
    ldr r0, [r5]
    mov r1, #0x80000000
    str r1, [sp]
    cmp r0, #0
    beq L__Z20ScriptCmdSetUnitDirAP18CSceneScriptThreadP12SScriptEvent__0215C510
    add r1, sp, #4
    add r2, sp, #0
    mov r3, #2
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z20ScriptCmdSetUnitDirAP18CSceneScriptThreadP12SScriptEvent__0215C510:
    cmp r4, #0
    ldrne r0, [sp, #4]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x88
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdSetUnitDirBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdSetUnitDirBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x88
    add r5, sp, #8
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r6, #0xb]
    str r0, [r6, #4]
    strb r1, [r6, #0xa]
    add r0, r2, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp, #8]
    mov r0, r7
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r0
    ldr r5, =gUtilGame
    str r1, [sp, #8]
    ldr r0, [r5]
    bl _ZN9CUtilGame19getUnitFieldPosYPctEt
    str r0, [sp, #4]
    ldr r0, [r5]
    mov r1, #0x80000000
    str r1, [sp]
    cmp r0, #0
    beq L__Z20ScriptCmdSetUnitDirBP18CSceneScriptThreadP12SScriptEvent__0215C5C4
    add r1, sp, #0
    add r2, sp, #4
    mov r3, #2
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z20ScriptCmdSetUnitDirBP18CSceneScriptThreadP12SScriptEvent__0215C5C4:
    cmp r4, #0
    ldrne r0, [sp, #4]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x88
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r6, #0xb]
    str r0, [r6, #4]
    strb r1, [r6, #0xa]
    add r0, r2, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp]
    mov r0, r7
    bl _Z17GetScriptUnitRefBPvi
    ldr r1, =gUtilGame
    str r0, [sp]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent__0215C660
    add r1, sp, #4
    add r2, sp, #8
    mov r3, #2
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent__0215C660:
    ldr r0, =gUtilGame
    ldr r1, [sp]
    ldr r0, [r0]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _ZN9CUtilGame22setUnitFieldPosPercentEtii
    ldr r0, [sp]
    mov r1, #0
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent__0215C690
    bl _ZN4Unit14clearWaypointsEv
L__Z22ScriptCmdSetUnitMotionP18CSceneScriptThreadP12SScriptEvent__0215C690:
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r6, #0xb]
    mov r1, #1
    ldr r5, =gUtilGame
    add r2, r2, #1
    strb r2, [r6, #0xb]
    strb r1, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r5]
    cmp r0, #0
    beq L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C750
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C750
    ldr r0, [r5]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C750
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    bne L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C750
    ldr r0, [sp, #4]
    add r0, r0, #4
    mov r1, r0, lsr #0x1f
    rsb r0, r1, r0, lsl #29
    add r0, r1, r0, ror #29
    str r0, [sp, #4]
L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C750:
    mvn r5, #0
    mov r6, #0
L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C758:
    mov r0, r6
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C77C
    bl _ZN4Unit12getRawUnitIdEv
    ldr r1, [sp]
    cmp r1, r0
    moveq r5, r6
    beq L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C788
L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C77C:
    add r6, r6, #1
    cmp r6, #0x64
    blt L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C758
L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C788:
    cmp r5, #0
    blt L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C7A8
    ldr r0, =gUtilGame
    ldr r2, [sp, #4]
    ldr r0, [r0]
    mov r1, r5
    sub r2, r2, #1
    bl _ZN9CUtilGame20setUnitIdleMotionDirEii
L__Z28ScriptCmdCheckBallHolderTeamP18CSceneScriptThreadP12SScriptEvent__0215C7A8:
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdSetTacticsUiHiddenP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdSetTacticsUiHiddenP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r6, #0xb]
    mov r4, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    str r0, [r6, #4]
    strb r2, [r6, #0xb]
    strb r4, [r6, #0xa]
    ldr r0, [r1]
    ldr r1, [sp]
    bl _ZN9CUtilGame18setTacticsUiHiddenEi
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r6, #0xb]
    str r0, [r6, #4]
    strb r1, [r6, #0xa]
    add r0, r2, #1
    strb r0, [r6, #0xb]
    ldr r0, [sp]
    cmp r0, #1
    bne L__Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent__0215C8A0
    bl _Z14GetUserTeamIdxv
    b L__Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent__0215C8A8
L__Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent__0215C8A0:
    bl _Z14GetUserTeamIdxv
    eor r0, r0, #1
L__Z27ScriptCmdCheckTeamFormationP18CSceneScriptThreadP12SScriptEvent__0215C8A8:
    str r0, [sp]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r0, =gLogicThink
    bl _Z19SetScriptMatchParamPvii
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r5, #0xb]
    strb r1, [r5, #0xa]
    str r0, [r5, #4]
    add r1, r2, #1
    strb r1, [r5, #0xb]
    ldr r0, [sp]
    mov r1, r7
    bl _Z18FindActiveUnitByNoti
    mov r7, r0
    ldr r1, [sp]
    mov r0, r6
    bl _Z25FindActiveUnitByScriptArgPvi
    ldr r1, [sp, #4]
    mov r5, r0
    cmp r1, #1
    ldrsh r0, [r7, #0x94]
    bhi L__Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent__0215C970
    bl _Z21GetUnitPitchSideByIdxi
    ldr r2, =gUtilGame
    mov r1, r0
    ldr r0, [r2]
    mov r2, r5
    b L__Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent__0215C988
L__Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent__0215C970:
    bl _Z21GetUnitPitchSideByIdxi
    mov r1, r0
    ldr r0, =gUtilGame
    mov r2, r5
    ldr r0, [r0]
    eor r1, r1, #1
L__Z25ScriptCmdSetUnitPitchSideP18CSceneScriptThreadP12SScriptEvent__0215C988:
    bl _ZN9CUtilGame15isInPenaltyAreaEiP18SUnitFieldPresence
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCmdSetUnitScriptFlagP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCmdSetUnitScriptFlagP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r4, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r4, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp]
    mov r0, r7
    bl _Z17GetScriptUnitRefBPvi
    str r0, [sp]
    mov r0, r0, lsl #0x10
    mov r1, r0, lsr #0x10
    ldr r0, =gUtilGame
    ldr r2, [sp, #4]
    ldr r0, [r0]
    bl _ZN9CUtilGame22setUnitActionParamByNoEti
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0xa8
    mov r5, #0
    mov r8, r1
    add r10, sp, #0x28
    mov r7, r0
    mov r4, #0x80
    mov r6, r2
    mov r0, r10
    mov r1, r5
    mov r2, r4
    mov r9, r5
    bl MI_CpuFill8
    mov r0, r7
    mov r2, r10
    mov r1, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r8, #0xb]
    mov r2, #1
    str r0, [r8, #4]
    add r1, r1, #1
    strb r2, [r8, #0xa]
    strb r1, [r8, #0xb]
    ldr r1, [sp, #0x28]
    sub r0, r2, #3
    cmp r1, r0
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB50
    sub r0, r2, #2
    cmp r1, r0
    mov r8, r2
    bne L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBF4
    bl _Z14GetUserTeamIdxv
    str r5, [sp]
    add r10, sp, #8
    ldr r7, =gUtilGame
    str r4, [sp, #4]
    mov r1, r0
    ldr r0, [r7]
    mov r2, r10
    mov r3, #0x10
    bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
    mov r4, r0
    cmp r4, #0
    ble L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CAE4:
    mov r0, r5, lsl #1
    ldrh r0, [r10, r0]
    mov r1, r9
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB40
    ldr r1, [sp, #0x34]
    cmp r1, #1
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB14
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    bne L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB40
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB14:
    ldr r0, [sp, #0x30]
    mov r1, r5, lsl #1
    cmp r0, #0
    ldr r0, [sp, #0x2c]
    mov r3, r8
    mov r2, r0, lsl #0xf
    ldrh r1, [r10, r1]
    ldr r0, [r7]
    moveq r3, r9
    mov r2, r2, lsr #0x10
    bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB40:
    add r5, r5, #1
    cmp r5, r4
    blt L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CAE4
    b L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB50:
    mov r8, r2
    bl _Z18GetOpponentTeamIdxv
    str r5, [sp]
    add r10, sp, #8
    ldr r7, =gUtilGame
    str r4, [sp, #4]
    mov r1, r0
    ldr r0, [r7]
    mov r2, r10
    mov r3, #0x10
    bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
    mov r4, r0
    cmp r4, #0
    ble L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB88:
    mov r0, r5, lsl #1
    ldrh r0, [r10, r0]
    mov r1, r9
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBE4
    ldr r1, [sp, #0x34]
    cmp r1, #1
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBB8
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    bne L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBE4
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBB8:
    ldr r0, [sp, #0x30]
    mov r1, r5, lsl #1
    cmp r0, #0
    ldr r0, [sp, #0x2c]
    mov r3, r8
    mov r2, r0, lsl #0xf
    ldrh r1, [r10, r1]
    ldr r0, [r7]
    moveq r3, r9
    mov r2, r2, lsr #0x10
    bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBE4:
    add r5, r5, #1
    cmp r5, r4
    blt L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CB88
    b L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CBF4:
    mov r0, r7
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r5
    str r0, [sp, #0x28]
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
    ldr r1, [sp, #0x34]
    cmp r1, #1
    beq L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC28
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    bne L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC28:
    ldr r0, [sp, #0x30]
    ldr r1, [sp, #0x28]
    cmp r0, #0
    ldr r2, [sp, #0x2c]
    ldr r0, =gUtilGame
    mov r3, #1
    mov r1, r1, lsl #0x10
    mov r2, r2, lsl #0xf
    ldr r0, [r0]
    moveq r3, #0
    mov r1, r1, lsr #0x10
    mov r2, r2, lsr #0x10
    bl _ZN9CUtilGame27applyUnitStunAndReleaseBallEtii
L__Z27ScriptCmdSetupScriptedMatchP18CSceneScriptThreadP12SScriptEvent__0215CC5C:
    mov r0, #1
    cmp r6, #0
    strne r0, [r6]
    mov r0, #1
    add sp, sp, #0xa8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r8, sp, #0
    mov r6, r0
    mov r5, r1
    mov r7, #0x80
    mov r4, r2
    mov r0, r8
    mov r2, r7
    mov r1, #0
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CCD0
    cmp r1, #1
    beq L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDC8
    b L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDEC
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CCD0:
    ldr r1, [sp, #4]
    cmp r1, #1
    subne r0, r7, #0x81
    cmpne r1, r0
    movne r0, #1
    strne r0, [sp, #4]
    ldr r0, [sp]
    mvn r1, #1
    cmp r0, r1
    beq L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD48
    add r1, r1, #1
    cmp r0, r1
    bne L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD8C
    ldr r7, =gUtilGame
    str r0, [r5, #0xc]
    mov r8, #0
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD10:
    bl _Z14GetUserTeamIdxv
    mov r1, r0
    ldr r0, [r7]
    mov r2, r8
    bl _ZN9CUtilGame11getTeamUnitEii
    mov r1, r0
    ldr r0, [r6]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z21SceneDirCameraPresetAPviii
    add r8, r8, #1
    cmp r8, #0xb
    blt L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD10
    b L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDB8
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD48:
    ldr r7, =gUtilGame
    str r0, [r5, #0xc]
    mov r8, #0
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD54:
    bl _Z18GetOpponentTeamIdxv
    mov r1, r0
    ldr r0, [r7]
    mov r2, r8
    bl _ZN9CUtilGame11getTeamUnitEii
    mov r1, r0
    ldr r0, [r6]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z21SceneDirCameraPresetAPviii
    add r8, r8, #1
    cmp r8, #0xb
    blt L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD54
    b L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDB8
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CD8C:
    mov r1, #0
    bl _Z18FindActiveUnitByNoti
    mov r1, r0
    ldr r0, [r6]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z21SceneDirCameraPresetAPviii
    str r0, [r5, #0xc]
    cmp r0, #0x16
    moveq r0, #1
    streqb r0, [r5, #0xa]
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDB8:
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    b L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDEC
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDC8:
    ldr r0, [r6]
    ldr r1, [r5, #0xc]
    bl _Z21SceneDirCameraPresetBPvi
    cmp r0, #0
    moveq r0, #1
    ldreqsb r1, [r5, #0xb]
    streqb r0, [r5, #0xa]
    addeq r0, r1, #1
    streqb r0, [r5, #0xb]
L__Z22ScriptCmdCameraPresetAP18CSceneScriptThreadP12SScriptEvent__0215CDEC:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x84
    add r6, sp, #4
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
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CE5C
    cmp r1, #1
    beq L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEB4
    b L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEEC
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CE5C:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    beq L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CE7C
    ldr r3, [sp, #0x10]
    add r1, sp, #8
    add r2, sp, #0xc
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CE7C:
    ldr r0, [sp, #0x10]
    str r0, [sp]
    ldr r0, [r7]
    ldr r1, [sp, #4]
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _Z21SceneDirCameraPresetCPvii
    str r0, [r5, #0xc]
    cmn r0, #1
    movle r0, #1
    strleb r0, [r5, #0xa]
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    b L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEE8
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEB4:
    ldr r0, [r7]
    ldr r1, [r5, #0xc]
    bl _Z21SceneDirCameraPresetDPvi
    cmp r0, #0
    beq L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CED8
    ldr r0, [r7]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEEC
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CED8:
    ldrsb r1, [r5, #0xb]
    mov r0, #1
    strb r0, [r5, #0xa]
    add r0, r1, #1
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEE8:
    strb r0, [r5, #0xb]
L__Z22ScriptCmdCameraPresetBP18CSceneScriptThreadP12SScriptEvent__0215CEEC:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCmdCameraWaitDoneP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCmdCameraWaitDoneP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x8c
    add r6, sp, #0xc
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
    ldr r0, [sp, #0x18]
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    str r0, [sp, #4]
    ldr r0, [sp, #0x20]
    str r0, [sp, #8]
    ldr r0, [r7]
    ldr r1, [sp, #0xc]
    ldr r2, [sp, #0x10]
    ldr r3, [sp, #0x14]
    bl _Z20SceneDirIsCameraBusyPv
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    cmp r4, #0
    strb r0, [r5, #0xb]
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x8c
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x84
    add r5, sp, #4
    mov r6, r0
    mov r8, r2
    mov r4, #0
    mov r9, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r9
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r1, =gUtilGame
    str r0, [r9, #4]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215CFFC
    add r1, sp, #8
    add r2, sp, #0xc
    mov r3, r4
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215CFFC:
    ldr r0, [sp, #8]
    ldr r6, [sp, #0xc]
    cmp r0, #0
    ldr r7, [sp, #0x10]
    mov r0, r0, lsl #0xc
    ble L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D028
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D034
L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D028:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D034:
    bl _ffix
    ldr r1, =gFieldEnvData
    mov r5, r0
    cmp r6, #0
    ldr r4, [r1, #0xd4]
    mov r0, r6, lsl #0xc
    ble L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D064
    bl _fflt
    mov r1, r0
    mov r0, #0x3f000000
    bl _fadd
    b L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D070
L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D064:
    bl _fflt
    mov r1, #0x3f000000
    bl _fsub
L__Z26ScriptCmdSetMatchHudActiveP18CSceneScriptThreadP12SScriptEvent__0215D070:
    bl _ffix
    ldr r1, =gFieldEnvData
    ldr r10, =gUtilGame
    ldr r1, [r1, #0xd8]
    cmp r7, #0
    add r6, r1, r0
    ldr r0, [r10]
    mov r1, #2
    moveq r7, #8
    bl _ZN9CUtilGame17setMatchHudActiveEi
    str r6, [sp]
    ldr r0, [r10]
    ldr r1, [sp, #4]
    mov r2, r7
    add r3, r4, r5
    bl _ZN9CUtilGame20setFieldScrollBoundsEiiii
    ldrsb r0, [r9, #0xb]
    mov r1, #1
    strb r1, [r9, #0xa]
    add r0, r0, #1
    strb r0, [r9, #0xb]
    cmp r8, #0
    ldrnesb r0, [r9, #0xa]
    strne r0, [r8]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x108
    add r7, sp, #0x88
    movs r6, r2
    mov r9, r0
    mov r8, r1
    mov r5, #0
    mov r1, #0
    mov r0, r7
    mov r2, #0x80
    mov r4, #1
    strne r5, [r6]
    bl MI_CpuFill8
    mov r0, r9
    mov r1, r8
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    strb r4, [r8, #0xa]
    ldrsb r1, [r8, #0xb]
    str r0, [r8, #4]
    cmp r6, #0
    add r0, r1, #1
    strb r0, [r8, #0xb]
    ldrnesb r0, [r8, #0xa]
    ldr r4, =gUtilGame
    strne r0, [r6]
    ldr r0, [r4]
    cmp r0, #0
    addeq sp, sp, #0x108
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0x108
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r4]
    ldr r4, =gBall
    bl _ZN9CUtilGame16allocShootRecordEv
    movs r8, r0
    addeq sp, sp, #0x108
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #0x88]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    cmp r0, #0
    beq L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1FC
    ldrb r1, [r0]
    mov r2, #1
    mov r7, r2
    cmp r1, #1
    cmpne r1, #5
    movne r7, #0
    mov r3, r2
    cmp r7, #0
    bne L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1D4
    ldrb r1, [r0]
    cmp r1, #2
    movne r3, #0
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1D4:
    cmp r3, #0
    bne L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1E8
    ldrb r0, [r0]
    cmp r0, #6
    movne r2, #0
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1E8:
    mov r0, #1
    cmp r2, #0
    movne r0, #0
    cmp r0, #0
    bne L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D208
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D1FC:
    add sp, sp, #0x108
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D208:
    ldr r0, [r4, #0x48]
    bl _Z7GetUniti
    movs r9, r0
    addeq sp, sp, #0x108
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _ZN4Unit10getTeamIdxEv
    ldr r11, =gUtilGame
    cmp r0, #0
    mov r10, #1
    movne r10, #0
    ldr r0, [r11]
    mov r1, r10
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    movs r7, r0
    addeq sp, sp, #0x108
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #0x88]
    add r2, sp, #0x14
    strh r0, [r8, #8]
    ldrsh r0, [r9, #0x94]
    mov r1, r10
    strb r0, [r8, #0xc]
    mov r0, #0
    strb r0, [r8, #0xf]
    ldrsh r0, [r7, #0x94]
    strb r0, [r8, #0xd]
    ldr r0, [r11]
    bl _ZN9CUtilGame21selectCpuShootCommandEiPi
    ldr r0, [sp, #0x14]
    mov r10, #1
    strh r0, [r8, #0xa]
    mov r0, #0
    stmia sp, {r0, r10}
    str r7, [sp, #8]
    str r0, [sp, #0xc]
    ldr r0, [r11]
    mov r1, r9
    mov r2, #0
    mov r3, #9
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r8
    bl _ZN11ShootRecord15setShooterPowerEi
    mov r0, #0
    stmia sp, {r0, r10}
    str r9, [sp, #8]
    mov r1, r7
    str r0, [sp, #0xc]
    mov r7, #8
    ldr r0, [r11]
    mov r2, #0
    mov r3, r7
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r8
    bl _ZN11ShootRecord14setKeeperPowerEi
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    ldr r1, =gPlayGoalTimers
    adds r8, r1, r0, lsl #3
    addeq sp, sp, #0x108
    moveq r0, r10
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r8
    mov r2, r7
    add r1, r4, #0x18
    bl MI_CpuCopy8
    ldr r0, [sp, #0x8c]
    strb r10, [r4, #0x5c]
    cmp r0, #1
    movne r10, #0
    mov r1, #1
    cmp r10, #0
    moveq r1, #0
    mov r0, r4
    bl _ZN9BallState14setShootFlag40Ei
    ldrb r0, [r4, #0x5f]
    tst r0, #0x40
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D460
    add r10, sp, #0x28
    mov r0, r4
    mov r1, r10
    mov r2, #0x60
    bl MI_CpuCopy8
    ldr r7, =gUtilGame
    ldr r0, [r7]
    bl _ZN9CUtilGame14getBallZoneIdxEv
    stmia sp, {r0, r10}
    str r9, [sp, #8]
    ldr r0, [r7]
    mov r3, #0x16
    ldmia r8, {r1, r2}
    bl _ZN9CUtilGame18launchGoalKickBallEv
    ldrh r3, [sp, #0x7a]
    ldr r0, [r7]
    ldr r1, [r9, #0x84]
    mov r3, r3, asr #4
    ldr lr, [r1, #4]
    ldr r1, [r1]
    ldr r7, =FX_SinCosTable_
    mov r3, r3, lsl #1
    mov r2, r8
    mov r8, r3, lsl #1
    add r3, r3, #1
    mov r3, r3, lsl #1
    ldrsh r12, [r7, r3]
    ldrsh r10, [r7, r8]
    mov r3, #0x64000
    mov r11, r12, asr #0x1f
    umull r9, r8, r10, r3
    mov r7, r10, asr #0x1f
    mov r3, #0x64000
    mla r8, r7, r3, r8
    adds r7, r9, #0x800
    adc r3, r8, #0
    mov r7, r7, lsr #0xc
    orr r7, r7, r3, lsl #20
    add r3, lr, r7
    str r3, [sp, #0x24]
    mov r3, #0x64000
    umull r8, r7, r12, r3
    mov r3, #0x64000
    mla r7, r11, r3, r7
    adds r8, r8, #0x800
    adc r3, r7, #0
    mov r7, r8, lsr #0xc
    str r1, [sp, #0x10]
    orr r7, r7, r3, lsl #20
    ldr r3, [sp, #0x10]
    str r1, [sp, #0x18]
    add r3, r3, r7
    add r1, sp, #0x18
    str lr, [sp, #0x1c]
    str r3, [sp, #0x20]
    bl _ZN9CUtilGame21calcSegmentPointCrossEPKlPK8FieldPos
    cmp r0, #0
    movlt r5, #1
    blt L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D448
    movgt r5, #2
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D448:
    ldrh r1, [sp, #0x7a]
    ldrsh r0, [sp, #0x7c]
    cmp r6, #0
    strh r1, [r4, #0x52]
    strh r0, [r4, #0x54]
    strne r5, [r6]
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D460:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D48C
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    bne L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D48C
    mov r0, r4
    mov r1, #0
    bl _ZN9BallState14setShootFlag40Ei
L__Z27ScriptCmdPositionMatchUnitsP18CSceneScriptThreadP12SScriptEvent__0215D48C:
    mov r0, #1
    add sp, sp, #0x108
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r1
    mov r6, #0x80
    mov r4, r2
    mov r0, r7
    mov r2, r6
    mov r1, #0
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D50C
    cmp r1, #1
    beq L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D540
    b L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D578
L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D50C:
    ldr r0, [r8]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z19SceneDirCameraMoveAPviii
    sub r1, r6, #0x81
    str r0, [r5, #0xc]
    cmp r0, r1
    movle r0, #1
    strleb r0, [r5, #0xa]
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    b L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D574
L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D540:
    ldr r0, [r8]
    ldr r1, [r5, #0xc]
    bl _Z23SceneDirCameraApplyMovePv
    cmp r0, #0
    beq L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D564
    ldr r0, [r8]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D578
L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D564:
    ldrsb r1, [r5, #0xb]
    mov r0, #1
    strb r0, [r5, #0xa]
    add r0, r1, #1
L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D574:
    strb r0, [r5, #0xb]
L__Z20ScriptCmdCameraMoveAP18CSceneScriptThreadP12SScriptEvent__0215D578:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x88
    add r7, sp, #8
    mov r6, r0
    mov r5, r1
    mov r4, r2
    mov r0, r7
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D5E4
    cmp r1, #1
    beq L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D644
    b L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D67C
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D5E4:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    beq L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D604
    ldr r3, [sp, #0x18]
    add r1, sp, #0xc
    add r2, sp, #0x10
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D604:
    ldr r0, [sp, #0x14]
    str r0, [sp]
    ldr r0, [sp, #0x18]
    str r0, [sp, #4]
    ldr r0, [r6]
    ldr r1, [sp, #8]
    ldr r2, [sp, #0xc]
    ldr r3, [sp, #0x10]
    bl _Z19SceneDirCameraMoveBPviii
    str r0, [r5, #0xc]
    cmn r0, #1
    movle r0, #1
    strleb r0, [r5, #0xa]
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    b L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D678
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D644:
    ldr r0, [r6]
    ldr r1, [r5, #0xc]
    bl _Z23SceneDirCameraApplyMovePv
    cmp r0, #0
    beq L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D668
    ldr r0, [r6]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D67C
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D668:
    ldrsb r1, [r5, #0xb]
    mov r0, #1
    strb r0, [r5, #0xa]
    add r0, r1, #1
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D678:
    strb r0, [r5, #0xb]
L__Z20ScriptCmdCameraMoveBP18CSceneScriptThreadP12SScriptEvent__0215D67C:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x88
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    ldr r1, [sp, #4]
    cmp r1, #0
    ble L__Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent__0215D6EC
    ldr r0, =0x00002710
    cmp r1, r0
    ble L__Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent__0215D6F4
L__Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent__0215D6EC:
    mov r0, #0x64
    str r0, [sp, #4]
L__Z20ScriptCmdCameraZoomAP18CSceneScriptThreadP12SScriptEvent__0215D6F4:
    ldr r0, [r7]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    bl _Z19SceneDirCameraZoomAPvii
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraZoomBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraZoomBP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    ldr r0, [sp, #4]
    ldr r1, [sp]
    cmp r0, #0
    rsblt r0, r0, #0
    strlt r0, [sp, #4]
    ldr r0, [r7]
    ldr r2, [sp, #4]
    and r1, r1, #0xff
    bl _Z19SceneDirCameraZoomBPvii
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraShakeP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraShakeP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x84
    add r4, sp, #4
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r0, [sp, #0x10]
    str r0, [sp]
    ldr r0, [r7]
    ldr r1, [sp, #4]
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _Z19SceneDirCameraShakePvii
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    cmp r5, #0
    strb r0, [r6, #0xb]
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z20ScriptCmdCameraResetP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z20ScriptCmdCameraResetP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    ldr r0, [r7]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    bl _Z19SceneDirCameraResetPv
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCmdSetMatchSlowMoP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCmdSetMatchSlowMoP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    ldr r0, [sp]
    cmp r0, #0
    ldr r0, [sp, #4]
    strlt r6, [sp]
    cmp r0, #0
    movlt r0, #0
    strlt r0, [sp, #4]
    blt L__Z23ScriptCmdSetMatchSlowMoP18CSceneScriptThreadP12SScriptEvent__0215D928
    cmp r0, #0x2000
    movgt r0, #0x2000
    strgt r0, [sp, #4]
L__Z23ScriptCmdSetMatchSlowMoP18CSceneScriptThreadP12SScriptEvent__0215D928:
    ldr r6, =gUtilGame
    ldr r1, [sp]
    ldr r0, [r6]
    bl _ZN9CUtilGame21setSlowMoTimerSecondsEi
    ldr r0, [r6]
    ldr r1, [sp, #4]
    bl _ZN9CUtilGame17setMatchTimeScaleEl
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x94
    add r7, sp, #0x14
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r7, =gUtilGame
    str r0, [r6, #4]
    ldr r0, [r7]
    cmp r0, #0
    beq L__Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent__0215DA1C
    mov r1, #1
    bl _ZN9CUtilGame18getEventPacketDataEi
    movs r3, r0
    beq L__Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent__0215DA1C
    ldr r0, [sp, #0x14]
    add r1, sp, #0xc
    str r0, [sp]
    ldr r0, [r7]
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame24updateMatchCameraOffsetAEv
    cmp r0, #0
    beq L__Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent__0215DA1C
    ldr r12, [sp, #0xc]
    ldr r4, [sp, #0x10]
    ldr r0, [r7]
    ldr r3, [sp, #0x14]
    add r1, sp, #8
    add r2, sp, #4
    str r12, [sp, #8]
    str r4, [sp, #4]
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
    ldr r4, [sp, #8]
L__Z25ScriptCmdSetCameraOffsetAP18CSceneScriptThreadP12SScriptEvent__0215DA1C:
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x94
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x94
    add r7, sp, #0x14
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r7, =gUtilGame
    str r0, [r6, #4]
    ldr r0, [r7]
    cmp r0, #0
    beq L__Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent__0215DAF0
    mov r1, #1
    bl _ZN9CUtilGame18getEventPacketDataEi
    movs r3, r0
    beq L__Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent__0215DAF0
    ldr r0, [sp, #0x14]
    add r1, sp, #0xc
    str r0, [sp]
    ldr r0, [r7]
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame24updateMatchCameraOffsetAEv
    cmp r0, #0
    beq L__Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent__0215DAF0
    ldr r12, [sp, #0xc]
    ldr r4, [sp, #0x10]
    ldr r0, [r7]
    ldr r3, [sp, #0x14]
    add r1, sp, #8
    add r2, sp, #4
    str r12, [sp, #8]
    str r4, [sp, #4]
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
    ldr r4, [sp, #4]
L__Z25ScriptCmdSetCameraOffsetBP18CSceneScriptThreadP12SScriptEvent__0215DAF0:
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x94
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x8c
    add r4, sp, #0xc
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r2, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r2, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    ldr r0, [sp, #0x14]
    cmp r0, #0
    addlt sp, sp, #0x8c
    movlt r0, #1
    ldmltfd sp!, {r4, r5, r6, r7, pc}
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    addeq sp, sp, #0x8c
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, pc}
    cmp r0, #0
    ldr r4, =gBall
    beq L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DBC0
    ldr r3, [sp, #0x18]
    add r1, sp, #0xc
    add r2, sp, #0x10
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DBC0:
    cmp r4, #0
    ldrne r5, =gUtilGame
    ldrne r0, [r5]
    cmpne r0, #0
    beq L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DD5C
    ldr r6, [r4]
    mov r12, #0x80000000
    ldr r3, [r4, #4]
    ldr r2, [r4, #8]
    mov r0, r4
    mov r1, #1
    str r12, [r4, #0x18]
    str r12, [r4, #0x1c]
    str r6, [r4, #0xc]
    str r3, [r4, #0x10]
    str r2, [r4, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r6, #0
    mov r0, r4
    mov r1, r6
    bl _ZN9BallState13setBallLockedEi
    ldr r0, [sp, #0x18]
    str r6, [r4, #0x34]
    str r6, [r4, #0x38]
    str r6, [r4, #0x3c]
    str r6, [r4, #0x30]
    str r6, [r4, #0x40]
    strb r6, [r4, #0x5c]
    strh r6, [r4, #0x54]
    str r0, [sp]
    ldr r0, [r5]
    ldr r2, [sp, #0xc]
    ldr r3, [sp, #0x10]
    add r1, sp, #4
    bl _ZN9CUtilGame22updateMatchCameraFocusEv
    cmp r0, #0
    beq L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DC7C
    ldr r1, [sp, #4]
    ldr r0, [sp, #8]
    mov r3, r1
    mov r2, r0
    str r3, [r4]
    str r2, [r4, #4]
    str r1, [r4, #0x18]
    str r0, [r4, #0x1c]
    str r1, [r4, #0x20]
    str r0, [r4, #0x24]
L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DC7C:
    mov r1, #0
    ldr r3, [sp, #0x14]
    ldr r2, [r4, #0x48]
    mov r5, r3, lsl #0xc
    sub r0, r1, #1
    str r0, [r4, #0x48]
    str r1, [r4, #0x44]
    strb r1, [r4, #0x58]
    cmp r3, #0
    moveq r1, #1
    mov r0, r4
    str r5, [r4, #8]
    str r5, [r4, #0x30]
    str r5, [r4, #0x40]
    str r2, [r4, #0x4c]
    bl _ZN9BallState14setBallStoppedEi
    ldr r0, =gUtilGame
    mov r1, #1
    ldr r0, [r0]
    bl _ZN9CUtilGame18getEventPacketDataEi
    cmp r0, #0
    beq L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DD5C
    ldr r1, [r4]
    str r1, [r0]
    ldr r1, [r4, #4]
    str r1, [r0, #4]
    ldr r1, [r4, #8]
    str r1, [r0, #8]
    ldr r1, [r4, #0x18]
    str r1, [r0, #0xc]
    ldr r1, [r4, #0x1c]
    str r1, [r0, #0x10]
    ldr r1, [r4, #0x30]
    str r1, [r0, #0x14]
    ldr r1, [r4, #0x38]
    str r1, [r0, #0x18]
    ldr r1, [r4, #0x48]
    strh r1, [r0, #0x1c]
    ldr r1, [r4, #0x4c]
    strh r1, [r0, #0x1e]
    ldrh r1, [r4, #0x52]
    strh r1, [r0, #0x20]
    ldrh r1, [r4, #0x56]
    strh r1, [r0, #0x22]
    ldrb r1, [r4, #0x5c]
    strb r1, [r0, #0x24]
    ldrb r1, [r4, #0x58]
    strb r1, [r0, #0x25]
    ldrb r1, [r4, #0x59]
    strb r1, [r0, #0x26]
    ldrb r1, [r4, #0x5d]
    strb r1, [r0, #0x27]
    ldrb r1, [r4, #0x5a]
    strb r1, [r0, #0x28]
    ldrb r1, [r4, #0x5b]
    strb r1, [r0, #0x29]
L__Z25ScriptCmdSetBallScriptPosP18CSceneScriptThreadP12SScriptEvent__0215DD5C:
    mov r0, #1
    add sp, sp, #0x8c
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x84
    add r8, sp, #4
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r8
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r2, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r2, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    cmp r4, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r4]
    ldr r0, [sp, #0xc]
    cmp r0, #0
    ble L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DDE0
    cmp r0, #0xc8
    ble L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DDE8
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DDE0:
    mov r0, #0x64
    str r0, [sp, #0xc]
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DDE8:
    ldr r0, [sp, #0x10]
    cmp r0, #0
    addlt sp, sp, #0x84
    movlt r0, #1
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    addeq sp, sp, #0x84
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, pc}
    ldr r0, [sp, #8]
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE88
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE24:
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE88
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE48
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE50
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE58
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE60
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE68
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE70
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE78
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE80
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE48:
    mov r4, #1
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE50:
    mov r4, #2
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE58:
    mov r4, #3
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE60:
    mov r4, #4
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE68:
    mov r4, #5
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE70:
    mov r4, #6
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE78:
    mov r4, #7
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE80:
    mov r4, #8
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE88:
    add sp, sp, #0x84
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DE94:
    ldr r0, [sp, #4]
    cmp r0, #0
    bge L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF10
    mvn r1, #0
    cmp r0, r1
    bne L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEB4
    bl _Z14GetUserTeamIdxv
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEC4
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEB4:
    sub r1, r1, #1
    cmp r0, r1
    bne L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEC8
    bl _Z18GetOpponentTeamIdxv
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEC4:
    mov r5, r0
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DEC8:
    ldr r6, =gUtilGame
    mov r8, #0
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DED0:
    ldr r0, [r6]
    mov r1, r5
    mov r2, r8
    bl _ZN9CUtilGame11getTeamUnitEii
    movs r1, r0
    beq L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF00
    ldr r0, [sp, #0x10]
    mov r2, r4
    str r0, [sp]
    ldr r0, [r7]
    ldr r3, [sp, #0xc]
    bl _Z23SceneDirCameraFocusUnitPvi
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF00:
    add r8, r8, #1
    cmp r8, #0xb
    blt L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DED0
    b L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF38
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF10:
    mov r1, #0
    bl _Z18FindActiveUnitByNoti
    movs r1, r0
    beq L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF38
    ldr r0, [sp, #0x10]
    mov r2, r4
    str r0, [sp]
    ldr r0, [r7]
    ldr r3, [sp, #0xc]
    bl _Z23SceneDirCameraFocusUnitPvi
L__Z27ScriptCmdSetUnitCameraFocusP18CSceneScriptThreadP12SScriptEvent__0215DF38:
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraTargetAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraTargetAP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r1, #1
    ldr r2, [sp]
    sub r0, r1, #2
    cmp r2, r0
    ldr r0, [r8]
    moveq r1, r6
    bl _Z21SceneDirCameraTargetAPvi
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r8, sp, #0
    mov r6, r0
    mov r5, r1
    mov r7, #0x80
    mov r4, r2
    mov r0, r8
    mov r2, r7
    mov r1, #0
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E028
    cmp r1, #1
    beq L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E05C
    b L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E07C
L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E028:
    ldr r1, [sp]
    sub r0, r7, #0x81
    cmp r1, r0
    movne r0, #1
    strne r0, [sp]
    ldr r0, [r6]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    bl _Z21SceneDirCameraTargetBPvii
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    b L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E07C
L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E05C:
    ldr r0, [r6]
    bl _Z21SceneDirCameraTargetCPvi
    cmp r0, #0
    moveq r0, #1
    ldreqsb r1, [r5, #0xb]
    streqb r0, [r5, #0xa]
    addeq r0, r1, #1
    streqb r0, [r5, #0xb]
L__Z22ScriptCmdCameraTargetBP18CSceneScriptThreadP12SScriptEvent__0215E07C:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraTargetCP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraTargetCP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r4, r0
    mov r7, r1
    mov r6, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r4
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r2, #1
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #4]
    strb r2, [r7, #0xa]
    add r0, r1, #1
    strb r0, [r7, #0xb]
    cmp r6, #0
    ldrnesb r0, [r7, #0xa]
    strne r0, [r6]
    ldr r0, [r4]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    bl _Z21SceneDirCameraTargetDPvi
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraTargetDP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraTargetDP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r4, r0
    mov r7, r1
    mov r6, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r4
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r2, #1
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #4]
    strb r2, [r7, #0xa]
    add r0, r1, #1
    strb r0, [r7, #0xb]
    cmp r6, #0
    ldrnesb r0, [r7, #0xa]
    strne r0, [r6]
    ldr r0, [r4]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z21SceneDirCameraTargetEPvi
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z19ScriptCmdCameraPanAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z19ScriptCmdCameraPanAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x90
    add r7, sp, #0x10
    mov r6, r0
    mov r5, r1
    mov r4, r2
    mov r0, r7
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r1, =gUtilGame
    str r0, [r5, #4]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z19ScriptCmdCameraPanAP18CSceneScriptThreadP12SScriptEvent__0215E1E4
    ldr r3, [sp, #0x1c]
    add r1, sp, #0x14
    add r2, sp, #0x18
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z19ScriptCmdCameraPanAP18CSceneScriptThreadP12SScriptEvent__0215E1E4:
    ldr r0, [sp, #0x1c]
    str r0, [sp]
    ldr r0, [sp, #0x20]
    str r0, [sp, #4]
    ldr r0, [sp, #0x24]
    str r0, [sp, #8]
    ldr r0, [sp, #0x28]
    str r0, [sp, #0xc]
    ldr r0, [r6]
    ldr r1, [sp, #0x10]
    ldr r2, [sp, #0x14]
    ldr r3, [sp, #0x18]
    bl _Z18SceneDirCameraPanAPviii
    ldrsb r0, [r5, #0xb]
    mov r1, #1
    strb r1, [r5, #0xa]
    add r0, r0, #1
    strb r0, [r5, #0xb]
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x90
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z19ScriptCmdCameraPanBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z19ScriptCmdCameraPanBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x90
    add r6, sp, #0x10
    mov r5, r0
    mov r7, r1
    mov r4, r2
    mov r0, r6
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r5
    mov r1, r7
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r7, #4]
    ldrsb r0, [r7, #0xb]
    mov r1, #1
    strb r1, [r7, #0xa]
    add r0, r0, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp, #0x18]
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    str r0, [sp, #4]
    ldr r0, [r5]
    ldr r2, [sp, #0x10]
    ldr r3, [sp, #0x14]
    bl _Z18SceneDirCameraPanBPviii
    mov r1, #0x80000000
    str r1, [sp, #8]
    ldr r1, =gUtilGame
    str r0, [sp, #0xc]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z19ScriptCmdCameraPanBP18CSceneScriptThreadP12SScriptEvent__0215E2E4
    ldr r3, [sp, #0x14]
    add r1, sp, #0xc
    add r2, sp, #8
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z19ScriptCmdCameraPanBP18CSceneScriptThreadP12SScriptEvent__0215E2E4:
    cmp r4, #0
    ldrne r0, [sp, #0xc]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x90
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z19ScriptCmdCameraPanCP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z19ScriptCmdCameraPanCP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x90
    add r8, sp, #0x10
    mov r6, r0
    mov r4, r2
    mov r7, #0
    mov r5, r1
    mov r0, r8
    mov r1, r7
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    mov r0, #1
    strb r0, [r5, #0xa]
    ldrsb r0, [r5, #0xb]
    mov r1, r7
    add r0, r0, #1
    strb r0, [r5, #0xb]
    ldr r0, [sp, #0x18]
    str r0, [sp]
    ldr r0, [sp, #0x1c]
    str r0, [sp, #4]
    ldr r0, [r6]
    ldr r2, [sp, #0x10]
    ldr r3, [sp, #0x14]
    bl _Z18SceneDirCameraPanBPviii
    mov r1, #0x80000000
    str r1, [sp, #8]
    ldr r1, =gUtilGame
    str r0, [sp, #0xc]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z19ScriptCmdCameraPanCP18CSceneScriptThreadP12SScriptEvent__0215E3A4
    ldr r3, [sp, #0x14]
    add r1, sp, #8
    add r2, sp, #0xc
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z19ScriptCmdCameraPanCP18CSceneScriptThreadP12SScriptEvent__0215E3A4:
    cmp r4, #0
    ldrne r0, [sp, #0xc]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x90
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z19ScriptCmdCameraPanDP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z19ScriptCmdCameraPanDP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r5, #0xb]
    mov r3, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r3, [r5, #0xa]
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z19ScriptCmdCameraPanDP18CSceneScriptThreadP12SScriptEvent__0215E430
    ldr r3, [sp, #0x10]
    add r1, sp, #8
    add r2, sp, #0xc
    bl _ZN9CUtilGame24updateMatchCameraOffsetCEv
L__Z19ScriptCmdCameraPanDP18CSceneScriptThreadP12SScriptEvent__0215E430:
    ldr r0, [sp, #0x10]
    str r0, [sp]
    ldr r0, [r6]
    ldr r1, [sp, #4]
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _Z18SceneDirCameraPanCPviii
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z19ScriptCmdCameraPanEP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z19ScriptCmdCameraPanEP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r6, #4]
    mov r0, #1
    strb r0, [r6, #0xa]
    ldrsb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    ldr r0, [r7]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z18SceneDirCameraPanDPvi
    cmp r5, #0
    ldrnesb r0, [r6, #0xa]
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x84
    add r9, sp, #4
    mov r8, r0
    mov r5, #0
    mov r7, r1
    mov r4, #0x80
    mov r6, r2
    mov r0, r9
    mov r1, r5
    mov r2, r4
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r9
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E540
    cmp r1, #1
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E5D0
    b L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E608
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E540:
    ldr r9, =gUtilGame
    ldr r0, [r9]
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E59C
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E59C
    ldr r0, [r9]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E59C
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    bne L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E59C
    ldr r0, [sp, #8]
    cmp r0, #0
    sublt r5, r4, #0x134
    blt L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E590
    movgt r5, #0xb4
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E590:
    ldr r0, [sp, #8]
    add r0, r0, r5
    str r0, [sp, #8]
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E59C:
    ldr r0, [sp, #0x10]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    str r0, [sp]
    ldr r0, [r8]
    ldr r1, [sp, #4]
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _Z21SceneDirCameraEffectBPvii
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #0xc]
    b L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E600
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E5D0:
    ldr r0, [r8]
    ldr r1, [r7, #0xc]
    bl _Z21SceneDirCameraEffectAPvii
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E5F4
    ldr r0, [r8]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E608
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E5F4:
    ldrsb r1, [r7, #0xb]
    mov r0, #1
    strb r0, [r7, #0xa]
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E600:
    add r0, r1, #1
    strb r0, [r7, #0xb]
L__Z22ScriptCmdCameraEffectAP18CSceneScriptThreadP12SScriptEvent__0215E608:
    cmp r6, #0
    ldrnesb r0, [r7, #0xa]
    strne r0, [r6]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E678
    cmp r1, #1
    beq L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6AC
    b L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6E4
L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E678:
    ldr r0, [r7]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r3, [sp, #8]
    bl _Z21SceneDirCameraEffectDPvii
    str r0, [r5, #0xc]
    ldr r0, [sp, #8]
    cmp r0, #0
    movlt r0, #1
    strltb r0, [r5, #0xa]
    ldrsb r0, [r5, #0xb]
    add r0, r0, #1
    b L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6E0
L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6AC:
    ldr r0, [r7]
    ldr r1, [r5, #0xc]
    bl _Z21SceneDirCameraEffectCPvii
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6D0
    ldr r0, [r7]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6E4
L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6D0:
    ldrsb r1, [r5, #0xb]
    mov r0, #1
    strb r0, [r5, #0xa]
    add r0, r1, #1
L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6E0:
    strb r0, [r5, #0xb]
L__Z22ScriptCmdCameraEffectBP18CSceneScriptThreadP12SScriptEvent__0215E6E4:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xe4
    add r4, sp, #0x64
    mov r10, r0
    mov r5, r1
    str r2, [sp]
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r10
    mov r1, r5
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r5, #0xb]
    str r0, [r5, #4]
    strb r1, [r5, #0xa]
    add r0, r2, #1
    strb r0, [r5, #0xb]
    ldr r0, [sp]
    cmp r0, #0
    subne r1, r1, #2
    strne r1, [r0]
    ldr r0, =gUtilGame
    ldr r0, [r0]
    cmp r0, #0
    addeq sp, sp, #0xe4
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r4, #0
    mov r0, r4
    bl _Z10IsUserTeami
    cmp r0, #0
    moveq r4, #1
    ldr r0, [sp, #0x64]
    mov r1, #1
    cmp r4, #0
    movne r1, #0
    cmp r0, #1
    ldr r0, [sp, #0x68]
    mov r8, r4
    movne r8, r1
    str r0, [sp, #8]
    cmp r0, #0xb
    movhs r0, #0
    strhs r0, [sp, #8]
    ldr r0, [sp, #0x6c]
    cmp r0, #1
    beq L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E7D0
    cmp r0, #2
    movne r1, r8
    mov r4, r1
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E7D0:
    ldr r0, =gUtilGame
    ldr r2, [sp, #0x70]
    ldr r0, [r0]
    mov r1, r8
    str r2, [sp, #4]
    bl _ZN9CUtilGame16getTeamPitchSideEi
    cmp r0, #0
    ldr r0, =gUtilGame
    mov r9, #1
    ldr r0, [r0]
    mov r1, r4
    movne r9, #0
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r1, r0
    ldr r0, =gUtilGame
    mov r7, #0
    ldr r0, [r0]
    mov r2, r7
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    mvn r4, #0x80000000
    mov r11, r0
    sub r5, r4, #0x80000000
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E828:
    ldr r0, =gUtilGame
    mov r1, r8
    ldr r0, [r0]
    mov r2, r7
    bl _ZN9CUtilGame11getTeamUnitEii
    movs r6, r0
    addeq r0, sp, #0x38
    streq r5, [r0, r7, lsl #2]
    beq L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E894
    bl _ZN4Unit12getRawUnitIdEv
    add r1, sp, #0x38
    str r0, [r1, r7, lsl #2]
    ldr r0, [r10]
    ldr r2, [sp, #4]
    mov r1, r6
    mov r3, r9
    bl _Z20SceneDirPlayCutscenePvii
    cmp r0, #0
    addne r0, sp, #0xc
    strne r4, [r0, r7, lsl #2]
    bne L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E894
    ldr r0, [r6, #0x84]
    ldr r0, [r0, #4]
    subs r1, r0, r11
    rsbmi r1, r1, #0
    add r0, sp, #0xc
    str r1, [r0, r7, lsl #2]
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E894:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E828
    mov r8, #0
    add r2, sp, #0x38
    add r5, sp, #0xc
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8AC:
    add r7, r8, #1
    cmp r7, #0xb
    bge L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8EC
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8B8:
    ldr r4, [r5, r7, lsl #2]
    ldr r3, [r5, r8, lsl #2]
    cmp r3, r4
    ble L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8E0
    ldr r1, [r2, r7, lsl #2]
    ldr r0, [r2, r8, lsl #2]
    str r3, [r5, r7, lsl #2]
    str r0, [r2, r7, lsl #2]
    str r4, [r5, r8, lsl #2]
    str r1, [r2, r8, lsl #2]
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8E0:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8B8
L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8EC:
    add r8, r8, #1
    cmp r8, #0xa
    blt L__Z26ScriptCmdPlayMatchCutsceneP18CSceneScriptThreadP12SScriptEvent__0215E8AC
    ldr r0, [sp, #8]
    add r2, sp, #0x38
    ldr r0, [r2, r0, lsl #2]
    mvn r1, #0
    cmp r0, r1
    ldrne r0, [sp, #8]
    addne r2, sp, #0xc
    ldrne r0, [r2, r0, lsl #2]
    subne r1, r1, #0x80000000
    cmpne r0, r1
    moveq r0, #0
    streq r0, [sp, #8]
    cmp r6, #0
    addeq sp, sp, #0xe4
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp]
    cmp r0, #0
    ldrne r0, [sp, #8]
    addne r1, sp, #0x38
    ldrne r1, [r1, r0, lsl #2]
    ldrne r0, [sp]
    strne r1, [r0]
    mov r0, #1
    add sp, sp, #0xe4
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0x84
    add r6, sp, #4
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
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #4]
    cmp r1, #0
    beq L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215E9B8
    cmp r1, #1
    beq L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215E9E0
    b L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA18
L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215E9B8:
    ldr r0, [sp, #0x10]
    str r0, [sp]
    ldr r0, [r7]
    ldr r1, [sp, #4]
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _Z21SceneDirCameraEffectEPvii
    ldrsb r1, [r5, #0xb]
    str r0, [r5, #0xc]
    b L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA10
L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215E9E0:
    ldr r0, [r7]
    ldr r1, [r5, #0xc]
    bl _Z21SceneDirCameraEffectFPvii
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA04
    ldr r0, [r7]
    bl _Z21SceneDirGetCameraCtrlv
    cmp r0, #0
    beq L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA18
L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA04:
    ldrsb r1, [r5, #0xb]
    mov r0, #1
    strb r0, [r5, #0xa]
L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA10:
    add r0, r1, #1
    strb r0, [r5, #0xb]
L__Z22ScriptCmdCameraEffectCP18CSceneScriptThreadP12SScriptEvent__0215EA18:
    cmp r4, #0
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCmdCheckEncountEventP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCmdCheckEncountEventP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r7, sp, #0
    mov r8, r0
    mov r5, r2
    mov r4, #0
    mov r6, r1
    mov r0, r7
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r6
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r1, =gUtilGame
    str r0, [r6, #4]
    ldr r0, [r1]
    cmp r0, #0
    beq L__Z26ScriptCmdCheckEncountEventP18CSceneScriptThreadP12SScriptEvent__0215EA8C
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    cmp r0, #0
    ldrneb r4, [r0, #0x15]
L__Z26ScriptCmdCheckEncountEventP18CSceneScriptThreadP12SScriptEvent__0215EA8C:
    ldrsb r0, [r6, #0xb]
    mov r1, #1
    strb r1, [r6, #0xa]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x84
    add r4, sp, #4
    mov r5, r0
    mov r9, r2
    mov r8, #0
    mov r10, r1
    mov r0, r4
    mov r1, r8
    mov r2, #0x80
    mov r7, #1
    bl MI_CpuFill8
    mov r0, r5
    mov r1, r10
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldr r4, =gUtilGame
    str r0, [r10, #4]
    ldr r0, [r4]
    cmp r0, #0
    beq L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB18
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    bne L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB40
L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB18:
    ldrsb r0, [r10, #0xb]
    strb r7, [r10, #0xa]
    cmp r9, #0
    add r0, r0, #1
    strb r0, [r10, #0xb]
    ldrnesb r0, [r10, #0xa]
    add sp, sp, #0x84
    strne r0, [r9]
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB40:
    ldr r11, =g3DFieldSprite
    b L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EBAC
L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB48:
    ldr r0, [r4]
    mov r1, r8
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    movs r6, r0
    beq L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EBA8
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink17updateUnitStaminaEP4Unit
    movs r5, r0
    beq L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EBA8
    mov r0, r6
    bl _ZN4Unit12getRawUnitIdEv
    mov r1, r0
    ldr r0, [r4]
    ldr r2, [r5, #0x28]
    ldr r3, [r5, #0x2c]
    bl _ZN9CUtilGame19setUnitFieldPosByNoEtll
    ldrb r3, [r5, #0x24]
    ldr r0, [r6, #0x84]
    mov r1, r6
    ldrb r2, [r0, #0x1d]
    str r7, [sp]
    ldr r0, [r11]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EBA8:
    add r8, r8, #1
L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EBAC:
    cmp r8, #0x16
    blt L__Z30ScriptCmdSetUnitAnimAndStaminaP18CSceneScriptThreadP12SScriptEvent__0215EB48
    ldrsb r0, [r10, #0xb]
    strb r7, [r10, #0xa]
    cmp r9, #0
    add r0, r0, #1
    strb r0, [r10, #0xb]
    ldrnesb r0, [r10, #0xa]
    strne r0, [r9]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdTriggerDirectionFxP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdTriggerDirectionFxP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r8, r0
    mov r4, r2
    mov r7, #0
    mov r5, r1
    mov r0, r6
    mov r1, r7
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r5, #4]
    ldr r0, [sp]
    mov r2, #1
    cmp r0, #1
    moveq r7, #1
    ldr r0, [sp, #4]
    mov r1, r7
    cmp r0, #1
    ldr r0, [r8]
    movne r2, #0
    bl _Z21SceneDirTriggerEffectPvi
    mov r0, #1
    ldrsb r1, [r5, #0xb]
    strb r0, [r5, #0xa]
    cmp r4, #0
    add r0, r1, #1
    strb r0, [r5, #0xb]
    ldrnesb r0, [r5, #0xa]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0xa8
    add r7, sp, #0x28
    mov r6, r0
    mov r8, #0
    mov r5, r1
    mov r4, #0x80
    mov r9, r2
    mov r0, r7
    mov r1, r8
    mov r2, r4
    bl MI_CpuFill8
    mov r0, r6
    mov r1, r5
    mov r2, r7
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    str r0, [r5, #4]
    ldrsb r2, [r5, #0xb]
    strb r1, [r5, #0xa]
    sub r0, r1, #3
    add r1, r2, #1
    strb r1, [r5, #0xb]
    ldr r1, [sp, #0x2c]
    cmp r1, r0
    bne L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED58
    bl _Z18GetOpponentTeamIdxv
    str r8, [sp]
    ldr r2, =gUtilGame
    str r4, [sp, #4]
    mov r1, r0
    add r6, sp, #8
    ldr r0, [r2]
    mov r2, r6
    mov r3, #0x10
    bl _ZN9CUtilGame22collectTeamRosterUnitsEiPtiii
    mov r7, r0
    cmp r7, #0
    ble L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED88
    ldr r4, =gLogicThink
    mov r5, r8
L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED20:
    ldr r0, [sp, #0x28]
    cmp r0, #0
    mov r0, r8, lsl #1
    ldrne r2, [sp, #0x30]
    ldrh r1, [r6, r0]
    moveq r2, r5
    mov r0, r4
    bl _Z20PlayFieldEffectAtPosPviii
    add r0, r8, #1
    mov r0, r0, lsl #0x10
    cmp r7, r0, asr #16
    mov r8, r0, asr #0x10
    bgt L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED20
    b L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED88
L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED58:
    mov r0, r6
    bl _Z17GetScriptUnitRefBPvi
    ldr r1, [sp, #0x28]
    str r0, [sp, #0x2c]
    cmp r1, #0
    ldr r1, [sp, #0x2c]
    ldrne r8, [sp, #0x30]
    mov r1, r1, lsl #0x10
    ldr r0, =gLogicThink
    mov r2, r8
    mov r1, r1, lsr #0x10
    bl _Z20PlayFieldEffectAtPosPviii
L__Z24ScriptCmdPlayFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215ED88:
    cmp r9, #0
    movne r0, #1
    strne r0, [r9]
    mov r0, #1
    add sp, sp, #0xa8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r0, r6
    mov r1, r5
    mov r2, r8
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    str r0, [r5, #4]
    ldrsb r2, [r5, #0xb]
    strb r1, [r5, #0xa]
    mov r0, r6
    add r1, r2, #1
    strb r1, [r5, #0xb]
    ldr r1, [sp, #4]
    bl _Z17GetScriptUnitRefBPvi
    mov r1, r7
    str r0, [sp, #4]
    bl _Z18FindActiveUnitByNoti
    cmp r0, #0
    beq L__Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215EE38
    ldr r1, [sp]
    cmp r1, #0
    mov r1, #0x4000
    beq L__Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215EE34
    bl _ZN4Unit13addFieldFlagsEt
    b L__Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215EE38
L__Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215EE34:
    bl _ZN4Unit16removeFieldFlagsEt
L__Z28ScriptCmdStopUnitFieldEffectP18CSceneScriptThreadP12SScriptEvent__0215EE38:
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCmdClearFieldEffectsP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCmdClearFieldEffectsP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r4, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r4, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp]
    ldr r2, [sp, #4]
    ldr r0, =gLogicThink
    bl _Z20ClearFieldEffectListPv
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x84
    add r9, sp, #4
    mov r8, r0
    mov r7, r2
    mov r5, #0
    mov r4, r1
    mov r0, r9
    mov r1, r5
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r4
    mov r2, r9
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    str r0, [r4, #4]
    mov r0, #1
    ldrsb r1, [r4, #0xb]
    strb r0, [r4, #0xa]
    add r0, r1, #1
    strb r0, [r4, #0xb]
    ldr r1, [sp, #4]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink14getCommandInfoEi
    movs r4, r0
    beq L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215F004
    ldrb r0, [r4, #0x13]
    tst r0, #6
    bne L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF44
    tst r0, #8
    beq L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EFA8
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF44:
    ldr r5, =gUtilGame
    ldr r0, [r5]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    beq L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF60
    ldr r0, [r5]
    b L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF80
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF60:
    ldrb r0, [r4, #0x13]
    tst r0, #2
    movne r0, #1
    moveq r0, #0
    cmp r0, #1
    bne L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF88
    ldr r0, =gUtilGame
    ldr r0, [r0]
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF80:
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    b L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF98
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF88:
    ldr r0, =gUtilGame
    mov r1, #1
    ldr r0, [r0]
    bl _ZN9CUtilGame24getAntiShootRecordBeforeEi
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EF98:
    mov r6, r0
    ldrb r5, [r6, #0x2e]
    ldrb r0, [r6, #0x2f]
    b L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EFAC
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EFA8:
    mov r0, r5
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215EFAC:
    cmp r5, #1
    ldreq r5, [r4, #0x20]
    beq L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215F004
    cmp r0, #1
    ldrne r5, [r4, #0x1c]
    bne L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215F004
    ldrsb r0, [r6, #0x24]
    bl _Z7GetUniti
    bl _ZN4Unit9getUnitIdEv
    mov r4, r0
    ldrsb r0, [r6, #0x20]
    ldrsh r5, [r6, #0x26]
    bl _Z7GetUniti
    bl _ZN4Unit9getUnitIdEv
    ldrsh r3, [r6, #0x22]
    mov r1, r4
    mov r2, r5
    str r3, [sp]
    mov r3, r0
    mov r0, r8
    bl _Z25CheckUnitHasCommandOfTypeP4Uniti
    mov r5, r0
L__Z24ScriptCondUnitHasCommandP18CSceneScriptThreadP12SScriptEvent__0215F004:
    cmp r7, #0
    strne r5, [r7]
    mov r0, #1
    add sp, sp, #0x84
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25CheckUnitHasCommandOfTypeP4Uniti(void) {}
#else
extern "C" asm void _Z25CheckUnitHasCommandOfTypeP4Uniti(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    ldr r4, =gLogicThink
    mov r10, r1
    mov r0, r4
    mov r9, r2
    mov r8, r3
    ldr r7, [sp, #0x20]
    bl _ZN4Unit16getCommandSlotIdEi
    mov r6, r0
    cmp r6, #0
    mov r5, #0
    ble L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F094
L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F050:
    mov r0, r4
    and r1, r5, #0xff
    bl _ZN4Unit19getCommandSlotCountEv
    ldrsh r1, [r0]
    ldrsh r3, [r0, #2]
    ldrsh r2, [r0, #4]
    cmp r10, r1
    ldrsh r1, [r0, #6]
    cmpeq r9, r3
    ldr r0, [r0, #8]
    cmpeq r8, r2
    bne L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F088
    cmp r7, r1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F088:
    add r5, r5, #1
    cmp r5, r6
    blt L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F050
L__Z25CheckUnitHasCommandOfTypeP4Uniti__0215F094:
    ldr r0, =gLogicThink
    mov r1, r7
    bl _ZN11CLogicThink14getCommandInfoEi
    ldr r0, [r0, #0x20]
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCondEventPacketParamAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCondEventPacketParamAP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldr r0, [r0, #8]
    cmp r4, #0
    mov r0, r0, asr #0xc
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCondEventPacketParamBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCondEventPacketParamBP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldr r0, [r0, #0x18]
    cmp r4, #0
    mov r0, r0, asr #0xc
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCmdSetUnitFacingDirP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCmdSetUnitFacingDirP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    mov r2, #1
    ldrsb r3, [r5, #0xb]
    strb r2, [r5, #0xa]
    ldr r1, =gUtilGame
    add r2, r3, #1
    strb r2, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r1]
    mov r1, r6
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldrb r0, [r0, #0x27]
    mov r0, r0, lsl #8
    orr r0, r0, #0x7f
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    bl _Z16AngleToDirectiont
    add r0, r0, #1
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCmdGiveBallToUnitP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCmdGiveBallToUnitP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r5, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r5, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp]
    ldr r0, =gUtilGame
    mov r1, r1, lsl #0x10
    ldr r0, [r0]
    mov r1, r1, lsr #0x10
    bl _ZN9CUtilGame18giveBallToUnitByNoEt
    cmp r4, #0
    strne r5, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondSetPieceStateAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondSetPieceStateAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame17getSetPieceStateAEv
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondSetPieceStateCP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondSetPieceStateCP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame17getSetPieceStateCEv
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondSetPieceStateBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondSetPieceStateBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame17getSetPieceStateBEv
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondMatchPlayStateP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondMatchPlayStateP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r7, r0
    mov r6, r1
    mov r4, r2
    mov r0, r5
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =g3DFieldSprite
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    cmp r4, #0
    ldr r0, [r0, #0x20]
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z29ScriptCmdSetFieldDisplayFlagsP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z29ScriptCmdSetFieldDisplayFlagsP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r7, r0
    mov r4, r2
    mov r8, #0
    mov r5, r1
    mov r0, r6
    mov r1, r8
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r1, [r5, #0xb]
    mov r7, #1
    ldr r6, =gRpgWorld
    add r1, r1, #1
    strb r1, [r5, #0xb]
    str r0, [r5, #4]
    mov r0, r6
    mov r1, r8
    strb r7, [r5, #0xa]
    bl _Z25SetFieldSpriteOverlayFlagPvi
    ldr r0, =g3DFieldSprite
    ldr r1, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite15setDisplayFlagsEi
    mov r0, r6
    mov r1, r7
    bl _Z25SetFieldSpriteOverlayFlagPvi
    cmp r4, #0
    strne r7, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCmdSetFieldSpriteFlagP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCmdSetFieldSpriteFlagP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r5, sp, #0
    mov r8, r0
    mov r6, r2
    mov r4, #0
    mov r7, r1
    mov r0, r5
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r5
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r7, #0xb]
    str r0, [r7, #4]
    strb r1, [r7, #0xa]
    add r0, r2, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp]
    cmp r0, #0
    ldr r0, =gRpgWorld
    moveq r1, r4
    bl _Z25SetFieldSpriteOverlayFlagPvi
    cmp r6, #0
    movne r0, #1
    strne r0, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCondMatchRuleFlagP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCondMatchRuleFlagP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r4, #1
    ldrsb r1, [r6, #0xb]
    str r0, [r6, #4]
    strb r4, [r6, #0xa]
    add r0, r1, #1
    strb r0, [r6, #0xb]
    ldr r1, [sp]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink20getMatchRuleFlag26C8Ev
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCmdSetMatchFlag3B4P18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCmdSetMatchFlag3B4P18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r8, r0
    mov r4, r2
    mov r5, #0
    mov r7, r1
    mov r0, r6
    mov r1, r5
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r7, #0xb]
    str r0, [r7, #4]
    strb r1, [r7, #0xa]
    add r0, r2, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp]
    cmp r0, #0
    ldr r0, =gUtilGame
    moveq r1, r5
    ldr r0, [r0]
    bl _ZN9CUtilGame15setMatchFlag3B4Eh
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCmdSetMatchFlag3B6P18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCmdSetMatchFlag3B6P18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r8, r0
    mov r4, r2
    mov r5, #0
    mov r7, r1
    mov r0, r6
    mov r1, r5
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r8
    mov r1, r7
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r7, #0xb]
    str r0, [r7, #4]
    strb r1, [r7, #0xa]
    add r0, r2, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp]
    cmp r0, #0
    ldr r0, =gUtilGame
    moveq r1, r5
    ldr r0, [r0]
    bl _ZN9CUtilGame15setMatchFlag3B6Eh
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCondActiveTacticsTeamP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCondActiveTacticsTeamP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x80
    mov r5, r2
    add r2, sp, #0
    mov r6, r1
    mov r4, #0
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r3, [r6, #0xb]
    mov r2, #1
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z27ScriptCondActiveTacticsTeamP18CSceneScriptThreadP12SScriptEvent__0215F7A0
    ldr r1, [sp]
    cmp r1, #1
    ldreqsb r4, [r0]
    beq L__Z27ScriptCondActiveTacticsTeamP18CSceneScriptThreadP12SScriptEvent__0215F7A0
    cmp r1, #2
    ldreqsb r4, [r0, #1]
L__Z27ScriptCondActiveTacticsTeamP18CSceneScriptThreadP12SScriptEvent__0215F7A0:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondTacticsCmdInfoP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondTacticsCmdInfoP18CSceneScriptThreadP12SScriptEvent(void)
{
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
    str r0, [r7, #4]
    strb r1, [r7, #0xa]
    add r0, r2, #1
    strb r0, [r7, #0xb]
    ldr r1, [sp]
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    cmp r6, #0
    beq L__Z24ScriptCondTacticsCmdInfoP18CSceneScriptThreadP12SScriptEvent__0215F82C
    cmp r0, #0
    ldrne r5, [r0, #0x10]
    str r5, [r6]
L__Z24ScriptCondTacticsCmdInfoP18CSceneScriptThreadP12SScriptEvent__0215F82C:
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif
