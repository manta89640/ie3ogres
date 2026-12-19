// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern int GetUnitTeamIdx(int unitIdx);

extern "C" {
void _Z10IsUserTeami(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z14GetUserTeamIdxv(void);
void _Z14IsPosInGoalNetlll(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z17GetTeamGoalBoundsi(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18CalcAngleDiffShorttt(void);
void _Z18FindActiveUnitByNoti(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18GetOpponentTeamIdxv(void);
void _Z18IsCoordInFieldRectllPK9FieldRect(void);
void _Z18IsPosInFieldBoundsll(void);
void _Z18IsTeamAttackingTopi(void);
void _Z20GetOpponentPitchSideP4Unit(void);
void _Z20IsBallHolderSameTeami(void);
void _Z20NotifyMatchBallEventi(void);
void _Z20SetMatchCameraTargetii(void);
void _Z21GetUnitPitchSideByIdxi(void);
void _Z22GetMiniBattleMatchFlagv(void);
void _Z22ReflectAngleHorizontalti(void);
void _Z24UpdatePlayScreenHudTimeri(void);
void _Z25FindActiveUnitByScriptArgPvi(void);
void _Z25PlayBallBounceSoundEffecti(void);
void _Z25ResetPlayScreenTacticsGfxPv(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _ZN11CLogicThink12isMiniBattleEv(void);
void _ZN11CLogicThink17getTacticsCmdInfoEm(void);
void _ZN11CLogicThink20buildTeamTacticsListEPvi(void);
void _ZN11CLogicThink20getTeamTacticsBufferEi(void);
void _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit(void);
void _ZN13EncountRecord17matchesResultSideEi(void);
void _ZN13SFieldEnvData12hasPitchWallEi(void);
void _ZN13SFieldEnvData15hasAnyPitchWallEv(void);
void _ZN13STacticsState10getTeamIdxEv(void);
void _ZN13STacticsState12setDurationAEi(void);
void _ZN13STacticsState12setDurationBEi(void);
void _ZN13STacticsState13isPhaseActiveEi(void);
void _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN6Random5RandBEm(void);
void _ZN9BallState12setNoArcFlagEh(void);
void _ZN9BallState13setBallFlag10Ei(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState14setShootFlag40Ei(void);
void _ZN9CUtilGame12getGoalLineYEil(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _ZN9CUtilGame15setTeamGoalFlagEih(void);
void _ZN9CUtilGame16getGoalNetDepthYEil(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17isMatchHudVisibleEv(void);
void _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_(void);
void _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos(void);
void _ZN9CUtilGame18findTeamGoalkeeperEi(void);
void _ZN9CUtilGame18getEventPacketDataEi(void);
void _ZN9CUtilGame18getTeamOnPitchSideEi(void);
void _ZN9CUtilGame18getTeamTacticsSlotEi(void);
void _ZN9CUtilGame18getThinkUnitBySlotEi(void);
void _ZN9CUtilGame18isMiniBattleActiveEv(void);
void _ZN9CUtilGame18setMatchTimerParamEi(void);
void _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii(void);
void _ZN9CUtilGame18setUnitFreezeTimerEP4Uniti(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii(void);
void _ZN9CUtilGame18updateBallSpinRateEv(void);
void _ZN9CUtilGame19canTeamStartTacticsEii(void);
void _ZN9CUtilGame19getTacticsStatBonusEP4Uniti(void);
void _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi(void);
void _ZN9CUtilGame19hasTeamTpForTacticsEii(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19isYCoordAheadOnSideElli(void);
void _ZN9CUtilGame20getActiveEventRecordEv(void);
void _ZN9CUtilGame20getUnitFieldPosByIdxEii(void);
void _ZN9CUtilGame20getUnitPositionGroupEP4Unit(void);
void _ZN9CUtilGame20isTeamTacticsFlagSetEii(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21getActiveTacticsStateEv(void);
void _ZN9CUtilGame21getTeamTacticsContextEi(void);
void _ZN9CUtilGame21hasActiveShootOrEventEii(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21rollTacticsTargetTeamEi(void);
void _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i(void);
void _ZN9CUtilGame22getActiveRecordIndicesEv(void);
void _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _ZN9CUtilGame22isTacticsBlockedByZoneEv(void);
void _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit(void);
void _ZN9CUtilGame23clearTeamTacticsCmdListEiii(void);
void _ZN9CUtilGame23countTeamUnitsAvailableEi(void);
void _ZN9CUtilGame23getActiveTacticsElapsedEv(void);
void _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti(void);
void _ZN9CUtilGame23getCurrentEncountRecordEv(void);
void _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit(void);
void _ZN9CUtilGame23updateActiveTacticsStepEv(void);
void _ZN9CUtilGame23updateShootBattleStateAEv(void);
void _ZN9CUtilGame23updateShootBattleStateBEv(void);
void _ZN9CUtilGame24clearAllUnitTacticsFlagsEv(void);
void _ZN9CUtilGame24focusCameraOnTacticsTeamEi(void);
void _ZN9CUtilGame24isTeamFeverTimerPositiveEi(void);
void _ZN9CUtilGame24isUnitEligibleForTacticsEii(void);
void _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit(void);
void _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl(void);
void _ZN9CUtilGame25freezeTeamUnitsForTacticsEii(void);
void _ZN9CUtilGame25getRelativeDirectionToPosEP18SUnitFieldPresencell(void);
void _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl(void);
void _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit(void);
void _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi(void);
void _ZN9CUtilGame27isTacticsCmdValidForContextEii(void);
void _ZdlPv(void);
void _s32_div_f(void);
extern u8 gGameData[];
extern u8 gMatchBattleCtrl[];
extern u8 gMatchCollisionHelperVtbl[];
extern u8 gMatchFrameTimer[];
extern u8 gWirelessUtil[];
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i(void) {}
#else
extern "C" asm void _ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x1c
    mov r8, r0
    mov r7, r1
    mov r6, r2
    mov r5, r3
    mov r9, #1
    mov r11, #0
    bl _ZN9CUtilGame18isMiniBattleActiveEv
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, r11
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gLogicThink
    bl _Z22GetMiniBattleMatchFlagv
    mov r4, r0
    cmp r4, #0x15
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02157FD4
    mov r4, #0x17
    bl _Z20SetMatchCameraTargetii
    mov r10, r0
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r10, r0
    addeq sp, sp, #0x1c
    moveq r0, r11
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02157FD4:
    mov r0, r7
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158018
    cmp r4, #0x16
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215800C
    bl _Z20SetMatchCameraTargetii
    mov r10, r0
    mov r0, r7
    bl _Z14GetUnitTeamIdxP4Unit
    cmp r10, r0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215800C:
    cmp r4, #0x17
    moveq r4, #0x18
    movne r4, #0x17
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158018:
    cmp r6, #0
    ldrne r0, =gBall
    ldrne r1, [r0]
    strne r1, [r6]
    ldrne r0, [r0, #4]
    strne r0, [r6, #4]
    cmp r4, #0x17
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021580EC
    cmp r4, #0x18
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215831C
    mov r0, r7
    cmp r5, #0
    strneb r9, [r5]
    bl _Z20IsBallHolderSameTeami
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158098
    ldr r1, =0x00040008
    cmp r5, #0
    strneb r11, [r5]
    str r1, [sp]
    mov r0, #0x50000
    str r0, [sp, #4]
    ldr r3, [r7, #0x84]
    mov r0, r8
    mov r1, r7
    mov r2, r6
    bl _ZN9CUtilGame17leadPassTargetPosEP4UnitP8FieldPosS3_ll
    cmp r0, #0
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021580C4
    add sp, sp, #0x1c
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158098:
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, #0x80000000
    mov r3, #2
    str r4, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    addeq sp, sp, #0x1c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021580C4:
    ldrb r4, [r5]
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, #0
    str r4, [sp]
    bl _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii
    add sp, sp, #0x1c
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021580EC:
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    bl _Z7GetUniti
    movs r1, r0
    mov r4, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158114
    mov r0, r8
    bl _ZN9CUtilGame23isUnitExemptFromEncountEP4Unit
    cmp r0, #0
    movne r4, #1
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158114:
    cmp r4, #0
    movne r4, #1
    moveq r4, #0
    cmp r6, #0
    ldrne r0, =gBall
    ldrne r1, [r0]
    strne r1, [r6]
    ldrne r0, [r0, #4]
    strne r0, [r6, #4]
    cmp r4, #0
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158168
    add r10, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, #0x80000000
    mov r3, #2
    str r10, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158168
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582EC
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158168:
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021581EC
    cmp r4, #0
    mov r10, #0x80000000
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021581EC
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    str r11, [sp]
    str r10, [sp, #4]
    mov r1, #0x30000
    str r1, [sp, #8]
    mov r1, r0
    str r9, [sp, #0xc]
    mov r0, #0xc0000
    str r0, [sp, #0x10]
    add r3, sp, #0x18
    mov r0, r8
    mov r2, r7
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021581EC
    cmp r6, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4
    ldr r0, [sp, #0x18]
    ldr r1, [r0, #0x84]
    ldr r0, [r1]
    str r0, [r6]
    ldr r0, [r1, #4]
    str r0, [r6, #4]
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021581EC:
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    cmn r0, #1
    ble L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582A8
    cmp r4, #0
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215822C
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r3, r9
    mov r2, #0x80000000
    str r4, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215822C
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582EC
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215822C:
    cmp r5, #0
    strneb r11, [r5]
    mov r0, r7
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    str r11, [sp]
    mov r0, #0x80000000
    str r0, [sp, #4]
    mov r0, #0x50000
    str r0, [sp, #8]
    add r3, sp, #0x18
    mov r0, r8
    mov r2, r7
    str r9, [sp, #0xc]
    mov r4, #0xc0000
    str r4, [sp, #0x10]
    bl _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i
    cmp r0, #0
    beq L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158290
    ldr r0, [sp, #0x18]
    ldr r0, [r0, #0x84]
    ldr r1, [r0, #4]
    ldr r0, [r0]
    stmia r6, {r0, r1}
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__02158290:
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, r11
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582A8:
    add r4, sp, #0x14
    mov r0, r8
    mov r1, r7
    mov r2, #0x80000000
    mov r3, #2
    str r4, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582EC
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, r11
    bl _ZN9CUtilGame19getUnitHomePositionEP4UnitP8FieldPosi
    cmp r5, #0
    strneb r11, [r5]
    b L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582EC:
    cmp r5, #0
    strneb r9, [r5]
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__021582F4:
    ldrb r4, [r5]
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, #0
    str r4, [sp]
    bl _ZN9CUtilGame18setUnitDribblePathEP4UnitP8FieldPosii
    add sp, sp, #0x1c
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27calcUnitFormationMoveTargetEP4UnitP8FieldPosS2_i__0215831C:
    mov r0, #0
    add sp, sp, #0x1c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i(void) {}
#else
extern "C" asm void _ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r6, r2
    ldr r2, [sp, #0x18]
    mov r8, r0
    mov r7, r1
    mov r5, r3
    bl _ZN9CUtilGame23getCpuShootFlagsForUnitEP4Uniti
    mov r4, r0
    mov r0, r8
    mov r1, r7
    bl _ZN9CUtilGame25shouldCpuAttemptLongShootEP4Unit
    orr r0, r4, r0
    orr r5, r5, r0
    mov r0, r8
    mov r1, r7
    mov r2, r5
    mov r3, r6
    bl _ZN9CUtilGame18calcShootTargetPosEP4UnitmP8FieldPos
    cmp r0, #0
    beq L__ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i__021583A4
    mov r0, r8
    mov r1, r7
    mov r2, r6
    mov r3, r5
    bl _ZN9CUtilGame24tryTriggerCpuShootActionEP4Unit
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame23evalUnitSupportPositionEP4UnitP8FieldPosS2_i__021583A4:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i(void) {}
#else
extern "C" asm void _ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x18
    mov r10, r0
    ldr r0, [sp, #0x48]
    movs r9, r2
    str r0, [sp, #0x48]
    ldr r0, [sp, #0x4c]
    str r1, [sp, #4]
    str r0, [sp, #0x4c]
    ldr r0, [sp, #0x50]
    str r3, [sp, #8]
    ldr r11, [sp, #0x40]
    ldr r8, [sp, #0x44]
    str r0, [sp, #0x50]
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__021583F8
    mov r0, r9
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    bne L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158404
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__021583F8:
    add sp, sp, #0x18
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158404:
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r0, #0
    mov r1, #4
    ldr r0, [sp, #0x4c]
    moveq r1, #0xb
    cmp r0, #0
    mvn r7, #0x80000000
    mvn r0, #0
    moveq r7, #0
    cmp r8, #0x80000000
    str r0, [sp, #0x10]
    movne r0, #1
    strne r0, [sp, #0xc]
    moveq r0, #0
    streq r0, [sp, #0xc]
    subs r5, r1, #1
    bmi L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158588
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215844C:
    ldr r1, [sp, #4]
    mov r0, r10
    mov r2, r5
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    ldr r2, [sp, #0x50]
    mov r0, r10
    mov r1, r4
    mov r3, r9
    bl _ZN9CUtilGame17isUnitFilteredOutEP4UnitmS1_
    cmp r0, #0
    bne L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    ldr r2, [r4, #0x84]
    ldr r3, [r9, #0x84]
    ldr r1, [r2]
    ldr r0, [r3]
    ldr r2, [r2, #4]
    subs r1, r0, r1
    ldr r0, [r3, #4]
    rsbmi r1, r1, #0
    subs r2, r0, r2
    ldr r0, [sp, #0xc]
    rsbmi r2, r2, #0
    cmp r0, #0
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__021584D8
    cmp r1, r8
    cmple r2, r8
    bgt L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    cmp r1, r11
    cmpge r2, r11
    blt L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__021584D8:
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    mov r6, r0
    ldr r0, [sp, #0xc]
    cmp r0, #0
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215852C
    cmp r6, r11
    blt L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    cmp r6, r8
    bgt L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    ldr r0, [sp, #0x4c]
    cmp r0, #0
    mov r0, #1
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215851C
    cmp r7, r6
    movgt r0, #0
    b L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158524
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215851C:
    cmp r7, r6
    movlt r0, #0
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158524:
    cmp r0, #0
    bne L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215852C:
    ldrsh r3, [r9, #0x94]
    ldr r2, [sp, #0x48]
    mov r1, r4
    str r3, [sp]
    mov r0, r10
    add r3, sp, #0x14
    bl _ZN9CUtilGame25findNearestOpponentToUnitEP4Unitl
    cmp r0, #0
    bne L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580
    ldr r0, [sp, #0x4c]
    cmp r0, #0
    mov r0, #1
    beq L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215856C
    cmp r7, r6
    movle r0, #0
    b L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158574
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215856C:
    cmp r7, r6
    movge r0, #0
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158574:
    cmp r0, #0
    movne r7, r6
    strne r5, [sp, #0x10]
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158580:
    subs r5, r5, #1
    bpl L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__0215844C
L__ZN9CUtilGame22calcUnitWingSupportPosEP4UnitP8FieldPosS2_i__02158588:
    ldr r0, [sp, #0x10]
    cmn r0, #1
    addle sp, sp, #0x18
    movle r0, #0
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r1, [sp, #4]
    ldr r2, [sp, #0x10]
    mov r0, r10
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    ldr r1, [sp, #8]
    str r0, [r1]
    mov r0, #1
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23findNearestActiveKeeperEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame23findNearestActiveKeeperEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mvn r6, #0x80000000
    mov r10, r0
    mov r9, r1
    sub r8, r6, #0x80000000
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    movs r7, r0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r11, =gUtilGame
    mov r5, #0
L__ZN9CUtilGame23findNearestActiveKeeperEi__021585EC:
    mov r0, r10
    mov r1, r9
    mov r2, r5
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq L__ZN9CUtilGame23findNearestActiveKeeperEi__02158648
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne L__ZN9CUtilGame23findNearestActiveKeeperEi__02158648
    ldr r0, [r11]
    mov r1, r4
    bl _ZN9CUtilGame20getUnitPositionGroupEP4Unit
    cmp r0, #2
    bne L__ZN9CUtilGame23findNearestActiveKeeperEi__02158648
    ldr r1, [r4, #0x84]
    ldr r2, [r7, #0x84]
    mov r0, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, r6
    ldrlesh r8, [r4, #0x94]
    movle r6, r0
L__ZN9CUtilGame23findNearestActiveKeeperEi__02158648:
    add r5, r5, #1
    cmp r5, #0xb
    blt L__ZN9CUtilGame23findNearestActiveKeeperEi__021585EC
    add r0, r10, r9, lsl #2
    str r8, [r0, #0x5a8]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState(void) {}
#else
extern "C" asm void _ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x28
    movs r4, r1
    mov r5, r0
    addeq sp, sp, #0x28
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrh r0, [r4, #0x52]
    mov r7, #1
    cmp r0, #0x8000
    movls r7, #0
    mov r0, r5
    mov r1, r7
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    addeq sp, sp, #0x28
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r4, #0x58]
    cmp r0, #0x16
    addeq sp, sp, #0x28
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    mov r0, r7
    bl _Z17GetTeamGoalBoundsi
    mov r2, #0x4000
    mov r6, r0
    mov r0, r5
    mov r1, r7
    rsb r2, r2, #0
    bl _ZN9CUtilGame16getGoalNetDepthYEil
    str r7, [r5, #0x59c]
    ldr r1, [r6, #8]
    ldr r3, [r6]
    add r1, r1, #0x4000
    sub r3, r3, #0x4000
    ldrh r2, [r4, #0x52]
    str r1, [sp, #0x20]
    str r3, [sp, #0x18]
    mov r1, r2, asr #4
    mov r3, r1, lsl #1
    add r1, r3, #1
    ldr r12, =FX_SinCosTable_
    mov lr, r1, lsl #1
    mov r3, r3, lsl #1
    ldrsh lr, [r12, lr]
    ldrsh r12, [r12, r3]
    str r0, [sp, #0x1c]
    str r0, [sp, #0x24]
    ldmia r4, {r0, r1}
    add r4, sp, #0x18
    add lr, r0, lr
    add r12, r1, r12
    mov r3, r4
    str r1, [sp, #0xc]
    str r0, [sp, #8]
    str lr, [sp, #0x10]
    str r12, [sp, #0x14]
    bl _Z18CalcAngleDiffShorttt
    cmp r0, #0
    beq L__ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState__0215878C
    add r1, sp, #8
    add r2, sp, #0
    mov r0, r4
    bl _ZN9CUtilGame18updateBallSpinRateEv
    cmp r0, #0
    beq L__ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState__0215878C
    ldr r2, [sp, #4]
    ldr r1, [sp]
    add sp, sp, #0x28
    mov r0, #1
    str r1, [r5, #0x5a0]
    str r2, [r5, #0x5a4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame23checkKeeperInterceptionEP4UnitP9BallState__0215878C:
    mov r0, #0x80000000
    str r0, [r5, #0x5a0]
    str r0, [r5, #0x5a4]
    mov r0, #0
    add sp, sp, #0x28
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::setBallTrailVisible(BOOL visible)
{
    this->tacticsActiveFlag = (visible == TRUE) ? 1 : 0;
}

BOOL CUtilGame::isTacticsActive(void)
{
    return this->tacticsActiveFlag == 1;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit(void) {}
#else
extern "C" asm void _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r5, =gLogicThink
    mov r0, r5
    bl _ZN11CLogicThink23getUnitFormationPosTypeEP4Unit
    mov r4, r0
    mov r0, r5
    bl _ZN11CLogicThink12isMiniBattleEv
    cmp r4, #8
    mov r1, #0
    addls pc, pc, r4, lsl #2
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__021587FC:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158820
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158848
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215882C
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158824
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215884C
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158830
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158840
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158828
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158820:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158824:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215884C
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158828:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215884C
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215882C:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158830
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158830:
    mov r1, #2
    cmp r0, #0
    moveq r1, #3
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158840:
    mov r1, #2
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158848:
    b L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215884C
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__0215884C:
    mov r1, #1
    cmp r0, #0
    moveq r1, #2
L__ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit__02158858:
    mov r0, r1
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame25applyTacticsMoveModifierAEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r3, r4, r5, r6, lr}
    sub sp, sp, #4
    movs r5, r1
    mov r6, r0
    mov r4, r2
    addeq sp, sp, #4
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, pc}
    ldr r1, [r5, #0x84]
    ldr r2, =gBall
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r4, #0
    strne r0, [r4]
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit
    mov r3, r0
    mov r4, #0
    mov r0, r6
    mov r1, r5
    mov r2, #0x80000000
    str r4, [sp]
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    moveq r0, r4
    movne r0, #1
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos(void) {}
#else
extern "C" asm void _ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos(void)
{
    stmfd sp!, {r4, r5, r6, r7, lr}
    sub sp, sp, #0xc
    movs r6, r1
    mov r7, r0
    mov r5, r2
    addeq sp, sp, #0xc
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, pc}
    bl _ZN9CUtilGame22getUnitTacticsRoleMaskEP4Unit
    mov r4, r0
    mov r0, r6
    bl _Z16GetUnitPitchSideP4Unit
    ldr r2, [r6, #0x84]
    ldr r1, =gBall
    mov r3, r0
    ldr r2, [r2, #4]
    ldr r1, [r1, #4]
    mov r0, r7
    bl _ZN9CUtilGame19isYCoordAheadOnSideElli
    cmp r0, #0
    mov r0, r7
    mov r2, #0x80000000
    mov r1, r6
    mov r3, r4
    str r5, [sp]
    beq L__ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos__02158958
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    beq L__ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos__0215896C
    add sp, sp, #0xc
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, pc}
L__ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos__02158958:
    bl _ZN9CUtilGame25isUnitClosestToBallHolderEP4Unitl
    cmp r0, #0
    addne sp, sp, #0xc
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, pc}
L__ZN9CUtilGame25applyTacticsMoveModifierBEP4UnitP8FieldPos__0215896C:
    mov r4, #0
    str r4, [sp]
    mov r2, #0x2b
    mov r0, r7
    mov r1, r6
    str r4, [sp, #4]
    mov r12, #5
    sub r3, r2, #0x2c
    str r12, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    mov r0, r4
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelperC1Ev(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelperC1Ev(void)
{
    ldr r2, =gMatchCollisionHelperVtbl
    mov r1, #0
    str r2, [r0]
    str r1, [r0, #4]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper12dtorCompleteEv(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper12dtorCompleteEv(void)
{
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper12dtorDeletingEv(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper12dtorDeletingEv(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    bl _ZdlPv
    mov r0, r4
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper18setCollisionParamsEmm(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper18setCollisionParamsEmm(void)
{
    stmib r0, {r1, r2}
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #8
    mov r4, r0
    ldr r0, =gFieldEnvData
    mov r5, r1
    mov r10, r2
    mov r9, r3
    mov r11, #1
    bl _ZN13SFieldEnvData15hasAnyPitchWallEv
    cmp r0, #0
    addeq sp, sp, #8
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r4, [r4, #4]
    ldr r2, [r10]
    ldr r1, [r4, #0xe0]
    ldr r0, [r4, #0xe8]
    ldr r3, [r9]
    sub r0, r0, r1
    add r0, r1, r0, asr #1
    str r2, [sp]
    cmp r0, r3
    mov r7, #0x4000
    ldr r2, [r4, #0xdc]
    ldr r1, [r4, #0xe4]
    ldr r0, [sp]
    sub r1, r1, r2
    add r1, r2, r1, asr #1
    movlt r7, #0xc000
    cmp r1, r0
    mov r8, #0
    ldr r0, =gFieldEnvData
    mov r1, #0
    str r3, [sp, #4]
    ldrh r5, [r5, #0x52]
    mov r6, #0
    movlt r8, #0x8000
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158A9C
    ldr r0, [sp]
    ldr r1, [r4, #0xdc]
    cmp r0, r1
    bgt L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158A9C
    sub r0, r1, r0
    add r0, r1, r0
    add r2, r0, #0x800
    b L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158ACC
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158A9C:
    ldr r0, =gFieldEnvData
    mov r1, #2
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158AE4
    ldr r0, [sp]
    ldr r1, [r4, #0xe4]
    cmp r0, r1
    blt L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158AE4
    sub r0, r0, r1
    add r0, r1, r0
    sub r2, r0, #0x800
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158ACC:
    mov r0, r5
    mov r1, r7
    str r2, [sp]
    mov r6, #1
    bl _Z22ReflectAngleHorizontalti
    mov r5, r0
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158AE4:
    ldr r0, =gFieldEnvData
    mov r1, r11
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B28
    ldr r0, [sp, #4]
    ldr r1, [r4, #0xe0]
    cmp r0, r1
    bgt L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B28
    sub r0, r1, r0
    add r0, r1, r0
    add r2, r0, #0x800
    mov r0, r5
    mov r1, r8
    mov r6, r11
    str r2, [sp, #4]
    b L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B68
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B28:
    ldr r0, =gFieldEnvData
    mov r1, #3
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B70
    ldr r0, [sp, #4]
    ldr r1, [r4, #0xe8]
    cmp r0, r1
    blt L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B70
    sub r0, r0, r1
    add r0, r1, r0
    sub r2, r0, #0x800
    mov r0, r5
    mov r1, r8
    str r2, [sp, #4]
    mov r6, #1
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B68:
    bl _Z22ReflectAngleHorizontalti
    mov r5, r0
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B70:
    cmp r6, #1
    bne L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B94
    ldr r0, [sp, #0x30]
    ldr r1, [sp]
    cmp r0, #0
    strneh r5, [r0]
    ldr r0, [sp, #4]
    str r1, [r10]
    str r0, [r9]
L__ZN21CMatchCollisionHelper20checkPitchWallBounceEP9BallState__02158B94:
    mov r0, #1
    cmp r6, #0
    moveq r0, #0
    add sp, sp, #8
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x2c
    mov r0, r2
    mov r9, r3
    ldr r5, [r0]
    ldr r0, [r9]
    ldr r8, [sp, #0x50]
    str r0, [sp, #0xc]
    mov r0, r1
    ldrh r0, [r0, #0x52]
    str r1, [sp, #0x10]
    ldr r1, [sp, #0x10]
    cmp r8, #0
    str r0, [sp, #8]
    ldrne r0, [sp, #8]
    ldr r7, [sp, #0x54]
    strneh r0, [r8]
    mov r0, r7
    ldr r11, [r1]
    str r2, [sp]
    mov r6, #0
    bl _Z17GetTeamGoalBoundsi
    movs r4, r0
    addeq sp, sp, #0x2c
    moveq r0, #0
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r1, #0
    add r0, sp, #0x14
    mov r2, #8
    bl MI_CpuFill8
    mov r1, r7, lsr #0x1f
    rsb r0, r1, r7, lsl #31
    add r1, r1, r0, ror #31
    add r2, r7, #1
    mov r3, #0x4800
    add r0, sp, #0x14
    str r3, [r0, r1, lsl #2]
    mov r1, r2, lsr #0x1f
    rsb r0, r1, r2, lsl #31
    add r1, r1, r0, ror #31
    mov r2, #0x800
    add r0, sp, #0x14
    str r2, [r0, r1, lsl #2]
    ldr r0, [r4, #8]
    ldr r1, [r4]
    add r12, r0, #0x800
    cmp r7, #0
    sub r3, r1, #0x800
    ldreq r0, [sp, #0x14]
    sub lr, r3, #0x4000
    rsbeq r1, r0, #0
    ldrne r1, [sp, #0x14]
    ldr r0, [r4, #4]
    cmp r7, #0
    add r0, r0, r1
    str r0, [sp, #0x14]
    ldreq r0, [sp, #0x18]
    ldr r1, [r4, #0xc]
    rsbeq r0, r0, #0
    streq r0, [sp, #4]
    ldrne r0, [sp, #0x18]
    add r10, r12, #0x4000
    strne r0, [sp, #4]
    ldr r0, [sp, #4]
    cmp r11, r3
    add r0, r1, r0
    mov r2, #0
    str r0, [sp, #0x18]
    blt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158CEC
    cmp r5, r3
    bgt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158CEC
    mov r1, r3, lsl #1
    ldr r2, [sp, #0x14]
    str r0, [sp, #0x28]
    add r0, r1, #0x800
    str r3, [sp, #0x1c]
    str r2, [sp, #0x20]
    str r3, [sp, #0x24]
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158CE4:
    sub r5, r0, r5
    b L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D94
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158CEC:
    cmp r11, r10
    blt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D24
    cmp r5, r10
    bgt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D24
    mov r0, r10, lsl #1
    ldr r1, [sp, #0x14]
    ldr r2, [sp, #0x18]
    str r1, [sp, #0x20]
    add r1, r0, #0x800
    mov r0, #0
    str r2, [sp, #0x28]
    str r10, [sp, #0x1c]
    str r10, [sp, #0x24]
    b L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D8C
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D24:
    cmp r11, r12
    bgt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D58
    cmp r5, r12
    blt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D58
    mov r0, r12, lsl #1
    ldr r2, [sp, #0x14]
    ldr r1, [sp, #0x18]
    str r2, [sp, #0x20]
    sub r0, r0, #0x800
    str r12, [sp, #0x1c]
    str r12, [sp, #0x24]
    str r1, [sp, #0x28]
    b L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158CE4
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D58:
    cmp r11, lr
    bgt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D98
    cmp r5, lr
    blt L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D98
    mov r0, lr, lsl #1
    ldr r1, [sp, #0x14]
    ldr r2, [sp, #0x18]
    str r1, [sp, #0x20]
    sub r1, r0, #0x800
    mov r0, #0
    str r2, [sp, #0x28]
    str lr, [sp, #0x1c]
    str lr, [sp, #0x24]
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D8C:
    strb r0, [sp, #0x58]
    sub r5, r1, r5
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D94:
    mov r2, #1
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158D98:
    cmp r2, #0
    beq L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158DEC
    ldr r0, [sp, #0x10]
    ldr r1, [sp, #0x10]
    ldrh r2, [r0, #0x52]
    ldr r0, [r0]
    ldr r1, [r1, #4]
    add r3, sp, #0x1c
    bl _Z18CalcAngleDiffShorttt
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158DEC
    ldr r0, [sp, #8]
    mov r1, #0x4000
    bl _Z22ReflectAngleHorizontalti
    cmp r8, #0
    strneh r0, [r8]
    ldr r0, [sp]
    orr r6, r6, #1
    str r5, [r0]
    ldr r0, [sp, #0xc]
    str r0, [r9]
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158DEC:
    ldrb r0, [sp, #0x58]
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E44
    cmp r7, #0
    beq L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E28
    cmp r7, #1
    bne L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E28
    ldr r1, [r4, #4]
    ldr r0, [r9]
    add r1, r1, #0x4000
    cmp r0, r1
    addlt r0, r1, #1
    strlt r0, [r9]
    orrlt r6, r6, #2
    b L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E44
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E28:
    ldr r1, [r4, #0xc]
    ldr r0, [r9]
    sub r1, r1, #0x4000
    cmp r0, r1
    subgt r0, r1, #1
    strgt r0, [r9]
    orrgt r6, r6, #2
L__ZN21CMatchCollisionHelper19checkGoalPostBounceEP9BallState__02158E44:
    mov r0, r6
    add sp, sp, #0x2c
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x18
    mov r8, r1
    ldrb r0, [r8, #0x5b]
    mov r7, r2
    mov r6, r3
    tst r0, #4
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r9, [r8, #0x10]
    ldr lr, [r8, #0xc]
    ldmia r8, {r4, r12}
    ldr r3, [r8, #0x1c]
    ldr r2, [r8, #0x18]
    ldr r1, [r8, #0x48]
    mov r5, #0
    str r4, [sp, #8]
    mov r0, r5
    str lr, [sp, #0x10]
    str r9, [sp, #0x14]
    str r12, [sp, #0xc]
    str r2, [sp]
    str r3, [sp, #4]
    cmp r1, #0
    ldr r4, =gFieldBounds
    bge L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158ED4
    ldrb r1, [r8, #0x5a]
    cmp r1, #0
    moveq r0, #1
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158ED4:
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158EEC
    add r0, sp, #0
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    moveq r5, #1
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158EEC:
    ldr r0, [sp, #8]
    cmp r5, #0
    movne r5, #1
    ldr r1, [sp, #0xc]
    moveq r5, #0
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    bne L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159094
    ldrb r0, [r8, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058
    ldr r0, [sp, #0x10]
    ldr r1, [sp, #0x14]
    bl _Z18IsPosInFieldBoundsll
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    cmp r7, #0
    bne L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058
    ldr r0, [sp, #0x10]
    ldr r1, [r4]
    cmp r0, r1
    ldrlt r0, [sp, #8]
    cmplt r0, r1
    bge L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158F8C
    cmp r5, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158F80
    ldr r0, [sp]
    cmp r0, r1
    bge L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FD0
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158F80:
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158F8C:
    ldr r0, [sp, #0x10]
    ldr r1, [r4, #8]
    cmp r0, r1
    ldrgt r0, [sp, #8]
    cmpgt r0, r1
    ble L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FD0
    cmp r5, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FC4
    ldr r0, [sp]
    cmp r0, r1
    ble L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FD0
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FC4:
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02158FD0:
    ldr r0, [sp, #0x14]
    ldr r1, [r4, #4]
    cmp r0, r1
    ldrlt r0, [sp, #0xc]
    cmplt r0, r1
    bge L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159014
    cmp r5, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159008
    ldr r0, [sp, #4]
    cmp r0, r1
    bge L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159008:
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159014:
    ldr r0, [sp, #0x14]
    ldr r1, [r4, #0xc]
    cmp r0, r1
    ldrgt r0, [sp, #0xc]
    cmpgt r0, r1
    ble L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058
    cmp r5, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__0215904C
    ldr r0, [sp, #4]
    cmp r0, r1
    ble L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__0215904C:
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159058:
    ldrb r0, [r8, #0x5b]
    tst r0, #1
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    bne L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159088
    ldr r0, [r8, #0x48]
    cmp r0, #0
    movge r0, #1
    movlt r0, #0
    cmp r0, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__021590BC
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159088:
    add sp, sp, #0x18
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__02159094:
    cmp r6, #0
    beq L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__021590BC
    ldr r0, [sp, #8]
    ldr r1, [sp, #0xc]
    ldr r2, [r8, #8]
    bl _Z14IsPosInGoalNetlll
    cmp r0, #0
    addne sp, sp, #0x18
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN21CMatchCollisionHelper17checkGoalNetEntryEP9BallState__021590BC:
    mov r0, #0
    add sp, sp, #0x18
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState(void) {}
#else
extern "C" asm void _ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState(void)
{
    ldr r3, [r0, #4]
    ldr r2, [r1]
    ldr r0, [r3, #0xdc]
    sub r0, r0, #0x20000
    cmp r2, r0
    strlt r0, [r1]
    blt L__ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState__021590F8
    ldr r0, [r3, #0xe4]
    add r0, r0, #0x20000
    cmp r2, r0
    strgt r0, [r1]
L__ZN21CMatchCollisionHelper16resetBounceFlagsEP9BallState__021590F8:
    ldr r0, [r3, #0xe0]
    ldr r2, [r1, #4]
    sub r0, r0, #0x3a000
    cmp r2, r0
    strlt r0, [r1, #4]
    bxlt lr
    ldr r0, [r3, #0xe8]
    add r0, r0, #0x3a000
    cmp r2, r0
    strgt r0, [r1, #4]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics13getStepLengthEv(void) {}
#else
extern "C" asm void _ZN12CBallPhysics13getStepLengthEv(void)
{
    ldr r2, [r0, #8]
    ldr r0, [r1, #0x38]
    smull r1, r0, r2, r0
    adds r2, r1, #0x800
    adc r1, r0, #0
    mov r0, r2, lsr #0xc
    orr r0, r0, r1, lsl #20
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics18advanceFlightTimerEP9BallState(void) {}
#else
extern "C" asm void _ZN12CBallPhysics18advanceFlightTimerEP9BallState(void)
{
    ldr r2, [r1, #0x44]
    ldr r0, [r0, #8]
    add r0, r2, r0
    str r0, [r1, #0x44]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics17rewindFlightTimerEP9BallState(void) {}
#else
extern "C" asm void _ZN12CBallPhysics17rewindFlightTimerEP9BallState(void)
{
    ldr r2, [r1, #0x44]
    ldr r0, [r0, #8]
    sub r0, r2, r0
    str r0, [r1, #0x44]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState(void) {}
#else
extern "C" asm void _ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r8, r1
    ldr r6, [r8, #0x44]
    ldr r4, [r8, #0x3c]
    smull r5, r1, r6, r6
    smull r7, r6, r4, r6
    adds r7, r7, #0x800
    adc r4, r6, #0
    adds r5, r5, #0x800
    ldr r6, =gUtilGame
    mov r9, r0
    mov lr, r7, lsr #0xc
    ldr r0, [r6]
    mov r7, r2
    ldr r2, [r9, #4]
    mov r6, r3
    adc r3, r1, #0
    mov r1, r5, lsr #0xc
    orr r1, r1, r3, lsl #20
    ldr r11, =0x00004E66
    ldr r5, [r0, #0x288]
    orr lr, lr, r4, lsl #20
    add r2, r2, #0xec
    ldr r4, [r8, #0x30]
    ldr r10, [r8, #0x40]
    mov r0, r1, asr #0x1f
    umull r12, r3, r1, r11
    mla r3, r0, r11, r3
    adds r1, r12, #0x800
    adc r0, r3, #0
    mov r1, r1, lsr #0xc
    orr r1, r1, r0, lsl #20
    sub r0, lr, r1
    add r0, r10, r0
    str r0, [r8, #0x30]
    mov r0, r7
    mov r1, r6
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    bne L__ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState__02159228
    ldr r2, [r9, #4]
    mov r0, r7
    mov r1, r6
    add r2, r2, #0xfc
    bl _Z18IsCoordInFieldRectllPK9FieldRect
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState__02159228:
    cmp r4, r5
    bgt L__ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState__02159240
    ldr r0, [r8, #0x30]
    cmp r0, r5
    subgt r0, r5, #1
    strgt r0, [r8, #0x30]
L__ZN12CBallPhysics21checkGoalBoxCollisionEP9BallState__02159240:
    cmp r4, r5
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r8, #0x30]
    cmp r0, r5
    addlt r0, r5, #1
    strlt r0, [r8, #0x30]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics20advanceBallRollAngleEP9BallState(void) {}
#else
extern "C" asm void _ZN12CBallPhysics20advanceBallRollAngleEP9BallState(void)
{
    ldrh r2, [r1, #0x56]
    ldr r0, [r1, #0x38]
    add r0, r2, r0, asr #5
    strh r0, [r1, #0x56]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics22updateBallGroundBounceEP9BallState(void) {}
#else
extern "C" asm void _ZN12CBallPhysics22updateBallGroundBounceEP9BallState(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r1
    ldr r0, [r7, #0x30]
    mov r6, r2
    mov r5, r3
    mov r4, #0
    cmp r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r7, #0x5a]
    cmp r0, #0
    beq L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021592B0
    ldr r0, [r7, #0x3c]
    cmp r0, #0x5000
    blt L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021592D4
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021592B0:
    ldrb r0, [sp, #0x1c]
    cmp r0, #0
    ldrneb r0, [r7, #0x5a]
    cmpne r0, #2
    ldrne r0, [sp, #0x18]
    cmpne r0, #5
    beq L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021592D4
    mov r0, #1
    bl _Z20NotifyMatchBallEventi
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021592D4:
    ldrb r0, [sp, #0x1c]
    cmp r0, #0
    ldrneb r0, [r7, #0x5a]
    cmpne r0, #2
    beq L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159310
    ldr r0, =g3DFieldSprite
    ldr r0, [r0]
    bl _Z25PlayBallBounceSoundEffecti
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159310
    mov r0, r7
    mov r1, #1
    bl _ZN9BallState13setBallFlag10Ei
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159310:
    ldrb r0, [r7, #0x5a]
    str r6, [r7, #0x20]
    str r5, [r7, #0x24]
    cmp r0, #2
    beq L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021593CC
    ldr r1, [r7, #0x38]
    ldr r0, =0x00000CCD
    umull r3, r2, r1, r0
    mla r2, r1, r4, r2
    mov r1, r1, asr #0x1f
    mla r2, r1, r0, r2
    adds r3, r3, #0x800
    ldr r1, [r7, #0x40]
    adc r2, r2, r4
    mov r3, r3, lsr #0xc
    orr r3, r3, r2, lsl #20
    cmp r1, #0
    mov r1, #0x800
    str r3, [r7, #0x38]
    ldrle r1, [r7, #0x3c]
    ble L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159394
    ldr r2, [r7, #0x44]
    add r0, r0, #0x9000
    umull r5, r3, r2, r0
    mla r3, r2, r4, r3
    mov r2, r2, asr #0x1f
    mla r3, r2, r0, r3
    adds r5, r5, r1
    adc r1, r3, r4
    mov r2, r5, lsr #0xc
    ldr r0, [r7, #0x3c]
    orr r2, r2, r1, lsl #20
    sub r1, r2, r0
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159394:
    ldr r0, =0x00000B33
    umull r3, r2, r1, r0
    mla r2, r1, r4, r2
    mov r1, r1, asr #0x1f
    mla r2, r1, r0, r2
    adds r3, r3, #0x800
    adc r1, r2, r4
    mov r0, r3, lsr #0xc
    orr r0, r0, r1, lsl #20
    ldr r1, [r7, #0x38]
    str r0, [r7, #0x3c]
    bl FX_Atan2Idx
    strh r0, [r7, #0x50]
    b L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021593E4
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021593CC:
    ldr r0, [r7, #0x38]
    cmp r0, #0
    ble L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021593E4
    subs r0, r0, #0x800
    str r0, [r7, #0x38]
    strmi r4, [r7, #0x38]
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__021593E4:
    ldrb r0, [r7, #0x5a]
    cmp r0, #0
    ldrne r0, [r7, #0x3c]
    ldrne r5, =0x00000CCD
    cmpne r0, r5
    mov r0, r7
    bge L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159478
    mov r1, #2
    str r4, [r7, #0x3c]
    bl _ZN9BallState12setNoArcFlagEh
    ldr r0, [r7, #0x38]
    cmp r0, r5
    bge L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159480
    ldr r5, [r7]
    mov r6, #0x80000000
    ldr r3, [r7, #4]
    ldr r2, [r7, #8]
    mov r0, r7
    mov r1, #1
    str r6, [r7, #0x18]
    str r6, [r7, #0x1c]
    str r5, [r7, #0xc]
    str r3, [r7, #0x10]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r4
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    strh r4, [r7, #0x54]
    strb r4, [r7, #0x58]
    b L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159480
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159478:
    mov r1, #1
    bl _ZN9BallState12setNoArcFlagEh
L__ZN12CBallPhysics22updateBallGroundBounceEP9BallState__02159480:
    mov r0, r7
    mov r1, r4
    str r4, [r7, #0x44]
    str r4, [r7, #0x40]
    str r4, [r7, #0x30]
    strh r4, [r7, #0x54]
    bl _ZN9BallState14setShootFlag40Ei
    ldrb r0, [r7, #0x5c]
    cmp r0, #1
    strneb r4, [r7, #0x5c]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN12CBallPhysics22setBallPositionAndPrevEP9BallStatelll(void) {}
#else
extern "C" asm void _ZN12CBallPhysics22setBallPositionAndPrevEP9BallStatelll(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldrh r12, [r1, #0x52]
    ldmib r1, {r4, lr}
    ldr r5, [r1]
    mov r12, r12, asr #8
    str r5, [r1, #0xc]
    str r4, [r1, #0x10]
    str lr, [r1, #0x14]
    strb r12, [r1, #0x5d]
    ldr r0, [sp, #0x10]
    stmia r1, {r2, r3}
    str r0, [r1, #8]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20selectCpuTeamTacticsEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame20selectCpuTeamTacticsEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x100
    mov r5, r0
    mov r8, r1
    mov r7, r2
    mov r9, #0
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    mov r4, r0
    mov r0, #0x64
    bl _ZN6Random5RandBEm
    mov r6, r0
    mov r0, r5
    bl _ZN9CUtilGame22isTacticsBlockedByZoneEv
    cmp r0, #0
    beq L__ZN9CUtilGame20selectCpuTeamTacticsEi__02159544
    ldrsb r0, [r4, #2]
    cmp r0, #0
    moveq r0, #1
    movne r0, r9
    cmp r8, r0
    moveq r6, #0x64
L__ZN9CUtilGame20selectCpuTeamTacticsEi__02159544:
    ldrsb r0, [r4, #2]
    add r2, sp, #0x80
    mov r1, r8
    cmp r8, r0
    mov r0, r5
    mov r3, #1
    moveq r6, #0
    bl _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi
    mov r5, r0
    cmp r5, #0
    ble L__ZN9CUtilGame20selectCpuTeamTacticsEi__0215960C
    cmp r6, #0x32
    bhs L__ZN9CUtilGame20selectCpuTeamTacticsEi__0215960C
    mov r0, #0
    mov r6, r0
    cmp r5, #0
    ble L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595B0
    add r2, sp, #0
L__ZN9CUtilGame20selectCpuTeamTacticsEi__0215958C:
    sub r3, r5, r6
    mov r1, r6, lsl #1
    add r3, r3, r3, lsl #2
    strh r3, [r2, r1]
    ldrh r1, [r2, r1]
    add r6, r6, #1
    cmp r6, r5
    add r0, r0, r1
    blt L__ZN9CUtilGame20selectCpuTeamTacticsEi__0215958C
L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595B0:
    bl _ZN6Random5RandBEm
    cmp r5, #0
    mov r6, #0
    ble L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595F0
    add r2, sp, #0
L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595C4:
    mov r3, r6, lsl #1
    ldrh r1, [r2, r3]
    sub r0, r0, r1
    cmp r0, #0
    addle r0, sp, #0x80
    ldrleh r0, [r0, r3]
    strle r0, [r7]
    ble L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595F0
    add r6, r6, #1
    cmp r6, r5
    blt L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595C4
L__ZN9CUtilGame20selectCpuTeamTacticsEi__021595F0:
    mov r0, #1
    ldrb r1, [r4, #4]
    mvn r0, r0, lsl r8
    and r0, r1, r0
    add sp, sp, #0x100
    strb r0, [r4, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
L__ZN9CUtilGame20selectCpuTeamTacticsEi__0215960C:
    ldrb r1, [r4, #4]
    mov r0, #1
    orr r0, r1, r0, lsl r8
    strb r0, [r4, #4]
    str r9, [r7]
    add sp, sp, #0x100
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23getActiveTacticsElapsedEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame23getActiveTacticsElapsedEv(void)
{
    ldrb r1, [r1]
    cmp r1, #4
    addls pc, pc, r1, lsl #2
    bx lr
L__ZN9CUtilGame23getActiveTacticsElapsedEv__02159638:
    bx lr
    b L__ZN9CUtilGame23getActiveTacticsElapsedEv__0215964C
    b L__ZN9CUtilGame23getActiveTacticsElapsedEv__02159654
    b L__ZN9CUtilGame23getActiveTacticsElapsedEv__0215965C
    b L__ZN9CUtilGame23getActiveTacticsElapsedEv__02159664
L__ZN9CUtilGame23getActiveTacticsElapsedEv__0215964C:
    mov r0, #0x19
    bx lr
L__ZN9CUtilGame23getActiveTacticsElapsedEv__02159654:
    mov r0, #0x19
    bx lr
L__ZN9CUtilGame23getActiveTacticsElapsedEv__0215965C:
    mov r0, #0x1b
    bx lr
L__ZN9CUtilGame23getActiveTacticsElapsedEv__02159664:
    mov r0, #9
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23updateActiveTacticsStepEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame23updateActiveTacticsStepEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x24
    str r1, [sp, #0x10]
    ldrsb r1, [r1]
    mov r6, #0
    add r2, sp, #0x1c
    ldr r5, =gLogicThink
    mov r10, r0
    mov r0, r5
    str r6, [r2]
    str r6, [r2, #4]
    mov r4, r6
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    str r0, [sp, #0x18]
    ldr r0, [sp, #0x10]
    ldrsb r1, [r0, #1]
    mov r0, r5
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    str r0, [sp, #0x14]
L__ZN9CUtilGame23updateActiveTacticsStepEv__021596B8:
    cmp r6, #0
    ldreq r0, [sp, #0x10]
    ldreqsb r8, [r0, #2]
    beq L__ZN9CUtilGame23updateActiveTacticsStepEv__021596DC
    ldr r0, [sp, #0x10]
    mov r8, #1
    ldrsb r0, [r0, #2]
    cmp r0, #0
    movne r8, #0
L__ZN9CUtilGame23updateActiveTacticsStepEv__021596DC:
    cmp r6, #0
    ldreq r9, [sp, #0x18]
    ldrne r9, [sp, #0x14]
    cmp r9, #0
    beq L__ZN9CUtilGame23updateActiveTacticsStepEv__02159774
    ldr r0, [sp, #0x10]
    mov r1, #1
    ldrb r0, [r0, #4]
    tst r0, r1, lsl r8
    moveq r1, #0
    cmp r1, #0
    bne L__ZN9CUtilGame23updateActiveTacticsStepEv__02159774
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame23getActiveTacticsElapsedEv
    mov r5, r0
    mov r7, #0
    add r11, sp, #0x1c
L__ZN9CUtilGame23updateActiveTacticsStepEv__02159724:
    mov r0, r10
    mov r1, r8
    mov r2, r7
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r1, r0
    beq L__ZN9CUtilGame23updateActiveTacticsStepEv__02159768
    str r4, [sp]
    mov r0, #2
    stmib sp, {r0, r4}
    mov r0, r10
    mov r2, r4
    mov r3, r5
    str r9, [sp, #0xc]
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    ldr r1, [r11, r6, lsl #2]
    add r0, r1, r0
    str r0, [r11, r6, lsl #2]
L__ZN9CUtilGame23updateActiveTacticsStepEv__02159768:
    add r7, r7, #1
    cmp r7, #0xb
    blt L__ZN9CUtilGame23updateActiveTacticsStepEv__02159724
L__ZN9CUtilGame23updateActiveTacticsStepEv__02159774:
    add r6, r6, #1
    cmp r6, #2
    blt L__ZN9CUtilGame23updateActiveTacticsStepEv__021596B8
    ldr r5, [sp, #0x1c]
    ldr r0, [sp, #0x10]
    ldr r4, [sp, #0x20]
    mov r1, r5
    bl _ZN13STacticsState12setDurationAEi
    ldr r0, [sp, #0x10]
    mov r1, r4
    bl _ZN13STacticsState12setDurationBEi
    cmp r5, r4
    ldrlt r0, [sp, #0x10]
    movlt r1, #2
    ldrge r0, [sp, #0x10]
    movge r1, #1
    strb r1, [r0, #3]
    ldr r0, [sp, #0x10]
    ldrb r0, [r0, #3]
    add sp, sp, #0x24
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22tickActiveTacticsStateEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame22tickActiveTacticsStateEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r8, r0
    mov r7, r1
    mov r6, r2
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    mov r4, r0
    mov r0, r8
    ldrsb r5, [r4, #2]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L__ZN9CUtilGame22tickActiveTacticsStateEv__0215980C
    cmp r5, #0
    streqb r7, [r4]
    streqb r6, [r4, #1]
    strneb r6, [r4]
    strneb r7, [r4, #1]
L__ZN9CUtilGame22tickActiveTacticsStateEv__0215980C:
    mov r0, r8
    bl _ZN9CUtilGame14isEventPlayingEv
    mov r0, r8
    mov r1, r4
    bl _ZN9CUtilGame23updateActiveTacticsStepEv
    mov r4, r0
    sub r0, r4, #1
    cmp r0, #1
    bhi L__ZN9CUtilGame22tickActiveTacticsStateEv__02159838
    mov r0, r8
    bl _ZN9CUtilGame24clearAllUnitTacticsFlagsEv
L__ZN9CUtilGame22tickActiveTacticsStateEv__02159838:
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19finishActiveTacticsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame19finishActiveTacticsEv(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, #0
    mov r1, r6
    bl _ZN9CUtilGame17setMatchPlayStateEh
    ldr r4, =g3DFieldSprite
    ldr r0, [r4]
    bl _Z25ResetPlayScreenTacticsGfxPv
    ldr r0, [r4]
    bl _Z24UpdatePlayScreenHudTimeri
    ldr r4, =gUtilGame
    ldr r0, [r4]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    mov r1, #3
    mov r5, r0
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    beq L__ZN9CUtilGame19finishActiveTacticsEv__02159898
    ldrsb r1, [r5, #2]
    ldr r0, [r4]
    mov r2, #0xf
    bl _ZN9CUtilGame25freezeTeamUnitsForTacticsEii
    ldmfd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame19finishActiveTacticsEv__02159898:
    mov r0, r5
    mov r1, #4
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldrsb r0, [r5, #2]
    mov r2, #0xf
    cmp r0, #0
    ldr r0, =gUtilGame
    moveq r6, #1
    ldr r0, [r0]
    mov r1, r6
    bl _ZN9CUtilGame25freezeTeamUnitsForTacticsEii
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24clearAllUnitTacticsFlagsEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame24clearAllUnitTacticsFlagsEv(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r9, r0
    add r8, r9, #0x214
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    mov r7, #0
    mov r5, r7
    mov r6, #1
    mov r4, r7
    mov r10, #0x100
L__ZN9CUtilGame24clearAllUnitTacticsFlagsEv__02159904:
    mov r0, r9
    mov r1, r7
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    cmp r0, #0
    beq L__ZN9CUtilGame24clearAllUnitTacticsFlagsEv__0215994C
    ldr r1, [r0, #0x88]
    ldrh r1, [r1, #0x1e]
    strh r1, [r8, #2]
    ldr r1, [r0, #0x84]
    ldrh r1, [r1, #0x16]
    tst r1, #0x100
    movne r1, r6
    moveq r1, r5
    strb r1, [r8]
    ldr r2, [r0, #0x88]
    mov r1, r10
    strh r4, [r2, #0x1e]
    bl _ZN4Unit16removeFieldFlagsEt
L__ZN9CUtilGame24clearAllUnitTacticsFlagsEv__0215994C:
    add r7, r7, #1
    cmp r7, #0x16
    add r8, r8, #4
    blt L__ZN9CUtilGame24clearAllUnitTacticsFlagsEv__02159904
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame26applyUnitTacticsStartFlagsEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame26applyUnitTacticsStartFlagsEi(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r6, r0
    add r5, r6, #0x214
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r4, #0
    mov r8, #0x100
    ldr r7, =gBall
    b L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__021599D8
L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__02159988:
    mov r0, r6
    mov r1, r4
    bl _ZN9CUtilGame18getThinkUnitBySlotEi
    cmp r0, #0
    ldrnesh r2, [r0, #0x94]
    ldrne r1, [r7, #0x48]
    cmpne r2, r1
    beq L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__021599D0
    ldr r3, [r0, #0x88]
    ldrh r1, [r5, #2]
    ldrh r2, [r3, #0x1e]
    add r1, r1, r2
    strh r1, [r3, #0x1e]
    ldrb r1, [r5]
    cmp r1, #0
    beq L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__021599D0
    mov r1, r8
    bl _ZN4Unit13addFieldFlagsEt
L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__021599D0:
    add r4, r4, #1
    add r5, r5, #4
L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__021599D8:
    cmp r4, #0x16
    blt L__ZN9CUtilGame26applyUnitTacticsStartFlagsEi__02159988
    add r0, r6, #0x214
    mov r1, #0
    mov r2, #0x58
    bl MI_CpuFill8
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23countTeamUnitsAvailableEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame23countTeamUnitsAvailableEi(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r8, #0
    mov r5, r0
    mov r4, r1
    mov r6, r8
    mov r7, #1
L__ZN9CUtilGame23countTeamUnitsAvailableEi__02159A10:
    mov r0, r5
    mov r1, r4
    mov r2, r8
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    cmp r0, #0
    beq L__ZN9CUtilGame23countTeamUnitsAvailableEi__02159A48
    ldr r0, [r0, #0x84]
    ldrh r0, [r0, #0x16]
    tst r0, #0x100
    movne r0, r7
    moveq r0, r6
    cmp r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame23countTeamUnitsAvailableEi__02159A48:
    add r8, r8, #1
    cmp r8, #0xb
    blt L__ZN9CUtilGame23countTeamUnitsAvailableEi__02159A10
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25freezeTeamUnitsForTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame25freezeTeamUnitsForTacticsEii(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, r0
    mov r6, r1
    mov r5, r2
    mov r4, #0
L__ZN9CUtilGame25freezeTeamUnitsForTacticsEii__02159A70:
    mov r0, r7
    mov r1, r6
    mov r2, r4
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r1, r0
    beq L__ZN9CUtilGame25freezeTeamUnitsForTacticsEii__02159A94
    mov r0, r7
    mov r2, r5
    bl _ZN9CUtilGame18setUnitFreezeTimerEP4Uniti
L__ZN9CUtilGame25freezeTeamUnitsForTacticsEii__02159A94:
    add r4, r4, #1
    cmp r4, #0xb
    blt L__ZN9CUtilGame25freezeTeamUnitsForTacticsEii__02159A70
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24focusCameraOnTacticsTeamEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame24focusCameraOnTacticsTeamEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    movs r6, r2
    mov r7, r1
    mov r4, #1
    beq L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AF4
    mov r5, #0
    bl _Z20SetMatchCameraTargetii
    cmp r7, r0
    bne L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AEC
    sub r0, r6, #2
    mov r1, r5
    cmp r0, #5
    bhi L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AE4
    mov r0, r4, lsl r0
    tst r0, #0x23
    movne r1, r4
L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AE4:
    cmp r1, #0
    movne r5, #1
L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AEC:
    cmp r5, #0
    moveq r4, #0
L__ZN9CUtilGame24focusCameraOnTacticsTeamEi__02159AF4:
    mov r0, r4
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isTacticsBlockedByZone(void)
{
    int zone = this->getBallZoneIdx();
    switch (zone)
    {
    case 2:
    case 3:
    case 7:
        return TRUE;
    default:
        return FALSE;
    }
}
#else
asm BOOL CUtilGame::isTacticsBlockedByZone(void)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame14getBallZoneIdxEv
    sub r2, r0, #2
    cmp r2, #5
    mov r0, #0
    ldmhifd sp!, {r3, pc}
    mov r1, #1
    mov r2, r1, lsl r2
    tst r2, #0x23
    movne r0, r1
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame22tryActivateUserTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame22tryActivateUserTacticsEii(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r4, r0
    mov r6, r1
    mov r5, #0
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    movne r0, r5
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r4
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    movne r0, r5
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r4
    mov r1, r6
    mov r2, #1
    bl _ZN9CUtilGame19canTeamStartTacticsEii
    cmp r0, #0
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame14getBallZoneIdxEv
    mov r2, r0
    mov r0, r4
    mov r1, r6
    bl _ZN9CUtilGame24focusCameraOnTacticsTeamEi
    cmp r0, #0
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r0, =gGameData
    ldrb r2, [r0, #0x8f]
    ldr r1, [r0]
    cmp r2, #1
    bne L__ZN9CUtilGame22tryActivateUserTacticsEii__02159BC4
    ldr r0, =0x00002328
    cmp r1, r0
    movlo r0, r5
    ldmlofd sp!, {r4, r5, r6, pc}
L__ZN9CUtilGame22tryActivateUserTacticsEii__02159BC4:
    ldr r1, [r4, #0x4c0]
    ldr r0, =0x51EB851F
    add r3, r1, #1
    umull r0, r1, r3, r0
    mov r1, r1, lsr #5
    mov r2, #0x64
    umull r0, r1, r2, r1
    subs r1, r3, r0
    str r3, [r4, #0x4c0]
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r4
    bl _ZN9CUtilGame21rollTacticsTargetTeamEi
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21rollTacticsTargetTeamEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame21rollTacticsTargetTeamEi(void)
{
    stmfd sp!, {r4, lr}
    bl _Z14GetUserTeamIdxv
    mov r4, r0
    bl _Z18GetOpponentTeamIdxv
    ldr r2, =gMatchBattleCtrl
    ldrb r1, [r2, r4]
    ldrb r0, [r2, r0]
    sub r0, r1, r0
    add r0, r0, r0, lsl #2
    adds r4, r0, #5
    movmi r4, #0
    cmp r4, #0x14
    mov r0, #0x64
    movgt r4, #0x14
    bl _ZN6Random5RandBEm
    cmp r0, r4
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21tryActivateCpuTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame21tryActivateCpuTacticsEii(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    mov r5, r0
    mov r6, r1
    mov r4, r2
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CA0
    mov r0, r5
    bl _ZN9CUtilGame22isTacticsBlockedByZoneEv
    cmp r0, #0
    beq L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CA0
    mov r0, r5
    mov r1, r6
    mov r2, #1
    bl _ZN9CUtilGame19canTeamStartTacticsEii
    cmp r0, #0
    bne L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CA8
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CA0:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CA8:
    mov r0, r5
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #7
    bne L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CD0
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    cmp r0, #0
    movlt r0, #0
    ldmltfd sp!, {r4, r5, r6, r7, r8, pc}
    b L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CD8
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CD0:
    add r0, r5, #0x300
    ldrsb r0, [r0, #0x34]
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CD8:
    bl _Z7GetUniti
    mov r7, r0
    cmp r7, #0
    beq L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CF8
    mov r0, r7
    bl _ZN4Unit10getTeamIdxEv
    cmp r6, r0
    beq L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159D00
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159CF8:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159D00:
    mov r0, r5
    bl _ZN9CUtilGame21rollTacticsTargetTeamEi
    cmp r0, #0
    beq L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159D60
    ldr r6, =gFieldEnvData
    mov r0, r7
    ldr r2, [r6, #0xec]
    ldr r1, [r6, #0xf4]
    add r1, r2, r1
    mov r8, r1, asr #1
    bl _Z20GetOpponentPitchSideP4Unit
    mov r1, r0
    mov r0, r5
    mov r2, #0
    bl _ZN9CUtilGame12getGoalLineYEil
    str r0, [r4, #4]
    str r8, [r4]
    ldr r2, [r6, #0xd8]
    mov r0, r5
    mov r1, r7
    bl _ZN9CUtilGame16isPosAheadOfUnitEP4Unitl
    cmp r0, #0
    moveq r0, #1
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame21tryActivateCpuTacticsEii__02159D60:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame17allocTacticsStateEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame17allocTacticsStateEv(void)
{
    stmfd sp!, {r4, lr}
    ldr r1, =gGameData
    ldrb r1, [r1, #0x1a]
    cmp r1, #0
    beq L__ZN9CUtilGame17allocTacticsStateEv__02159DA0
    ldr r1, =gWirelessUtil
    ldrb r1, [r1, #0x64]
    cmp r1, #0
    moveq r1, #0
    streqb r1, [r0, #0x1a5]
    ldreq r0, [r0, #0x20c]
    ldmeqfd sp!, {r4, pc}
L__ZN9CUtilGame17allocTacticsStateEv__02159DA0:
    add r1, r0, #0x100
    ldrsb r2, [r1, #0xa5]
    add r2, r2, #1
    strb r2, [r0, #0x1a5]
    ldrsb r1, [r1, #0xa5]
    cmp r1, #4
    movge r1, #0
    strgeb r1, [r0, #0x1a5]
    add r1, r0, #0x100
    ldrsb r2, [r1, #0xa5]
    ldr r0, [r0, #0x20c]
    mov r1, #0
    add r4, r0, r2, lsl #3
    mov r0, r4
    mov r2, #8
    bl MI_CpuFill8
    mov r0, r4
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame21getActiveTacticsStateEv(void) {}
#else
extern "C" asm void _ZN9CUtilGame21getActiveTacticsStateEv(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r1, =gGameData
    mov r5, r0
    ldrb r1, [r1, #0x1a]
    add r0, r5, #0x100
    ldrsb r4, [r0, #0xa5]
    cmp r1, #0
    beq L__ZN9CUtilGame21getActiveTacticsStateEv__02159E24
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    ldreq r0, [r5, #0x20c]
    ldmeqfd sp!, {r3, r4, r5, pc}
L__ZN9CUtilGame21getActiveTacticsStateEv__02159E24:
    mov r0, r5
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    beq L__ZN9CUtilGame21getActiveTacticsStateEv__02159E44
    mov r0, r5
    bl _ZN9CUtilGame22getActiveRecordIndicesEv
    cmp r0, #0
    ldrnesb r4, [r0, #9]
L__ZN9CUtilGame21getActiveTacticsStateEv__02159E44:
    cmp r4, #0
    movlt r0, #0
    ldrge r0, [r5, #0x20c]
    addge r0, r0, r4, lsl #3
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

int CUtilGame::getTeamTacticsContext(int teamIdx)
{
    if (this->isTacticsBlockedByZone())
    {
        return 4;
    }
    if (gBall.ownerUnitIdx < 0)
    {
        return 0;
    }
    return teamIdx == GetUnitTeamIdx(gBall.ownerUnitIdx) ? 2 : 3;
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24isUnitEligibleForTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame24isUnitEligibleForTacticsEii(void)
{
    stmfd sp!, {r4, lr}
    mov r0, r1
    bl _Z18IsTeamAttackingTopi
    ldr r1, =gBall
    mov r4, r0
    ldr r0, [r1, #0x48]
    cmp r0, #0
    blt L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159EE0
    bl _Z7GetUniti
    cmp r0, #0
    beq L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159EE0
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    movne r0, #0xa
    ldmnefd sp!, {r4, pc}
L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159EE0:
    cmp r4, #0
    bne L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159F08
    ldr r1, =gBall
    ldr r0, =gFieldEnvData
    ldr r1, [r1, #4]
    ldr r0, [r0, #0xd8]
    cmp r1, r0
    blt L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159F24
    mov r0, #2
    ldmfd sp!, {r4, pc}
L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159F08:
    ldr r1, =gBall
    ldr r0, =gFieldEnvData
    ldr r1, [r1, #4]
    ldr r0, [r0, #0xd8]
    cmp r1, r0
    movlt r0, #2
    ldmltfd sp!, {r4, pc}
L__ZN9CUtilGame24isUnitEligibleForTacticsEii__02159F24:
    mov r0, #3
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame27isTacticsCmdValidForContextEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame27isTacticsCmdValidForContextEii(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r0, =gLogicThink
    mov r5, r2
    mov r4, r3
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    ldrb r1, [r0]
    cmp r1, #1
    bne L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F60
    cmp r5, #4
    cmpne r5, #0
    bne L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F68
L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F60:
    cmp r1, r5
    bne L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F80
L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F68:
    ldrb r0, [r0, #1]
    cmp r0, #1
    cmpne r1, #4
    cmpne r0, r4
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, pc}
L__ZN9CUtilGame27isTacticsCmdValidForContextEii__02159F80:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19hasTeamTpForTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame19hasTeamTpForTacticsEii(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    ldr r5, =gLogicThink
    mov r6, r2
    mov r0, r5
    bl _ZN11CLogicThink11getTeamInfoEi
    mov r4, r0
    cmp r6, #0
    movle r0, #0
    ldmlefd sp!, {r4, r5, r6, pc}
    mov r0, r5
    mov r1, r6
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    ldrb r1, [r4, #0x43]
    ldrh r0, [r0, #4]
    cmp r1, r0
    movge r0, #1
    movlt r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19canTeamStartTacticsEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame19canTeamStartTacticsEii(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    mov r5, r0
    mov r4, r1
    cmp r2, #0
    beq L__ZN9CUtilGame19canTeamStartTacticsEii__0215A030
    ldr r0, =gBall
    ldrb r0, [r0, #0x5c]
    cmp r0, #0
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    addne sp, sp, #0x80
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame23countTeamUnitsAvailableEi
    cmp r0, #0
    addne sp, sp, #0x80
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
L__ZN9CUtilGame19canTeamStartTacticsEii__0215A030:
    add r6, sp, #0
    mov r8, #0
    mov r0, r5
    mov r1, r4
    mov r2, r6
    mov r3, r8
    bl _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi
    mov r7, r0
    b L__ZN9CUtilGame19canTeamStartTacticsEii__0215A07C
L__ZN9CUtilGame19canTeamStartTacticsEii__0215A054:
    mov r0, r8, lsl #1
    ldrh r2, [r6, r0]
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame19hasTeamTpForTacticsEii
    cmp r0, #0
    addne sp, sp, #0x80
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, r7, r8, pc}
    add r8, r8, #1
L__ZN9CUtilGame19canTeamStartTacticsEii__0215A07C:
    cmp r8, r7
    blt L__ZN9CUtilGame19canTeamStartTacticsEii__0215A054
    mov r0, #0
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23clearTeamTacticsCmdListEiii(void) {}
#else
extern "C" asm void _ZN9CUtilGame23clearTeamTacticsCmdListEiii(void)
{
    add r0, r0, #0xbe
    cmp r3, #0x40
    add r0, r0, #0x300
    add r0, r0, r1, lsl #7
    movgt r3, #0x40
    sub r1, r3, r2
    add r0, r0, r2, lsl #1
    mov r2, r1, lsl #1
    ldr r12, =MI_CpuFill8
    mov r1, #0
    bx r12
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25refreshTeamTacticsCmdListEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame25refreshTeamTacticsCmdListEi(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    add r0, r5, #0xbe
    mov r4, r1
    add r1, r0, #0x300
    ldr r0, =gLogicThink
    add r1, r1, r4, lsl #7
    mov r2, #1
    bl _ZN11CLogicThink20buildTeamTacticsListEPvi
    add r1, r5, r4
    strb r0, [r1, #0x3bb]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame25rebuildTeamTacticsCmdListEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame25rebuildTeamTacticsCmdListEi(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    ldr r0, =gLogicThink
    mov r4, r1
    bl _ZN11CLogicThink20getTeamTacticsBufferEi
    mov r2, #0
    mov lr, r2
    add r3, r5, r4, lsl #7
L__ZN9CUtilGame25rebuildTeamTacticsCmdListEi__0215A118:
    ldrsh r12, [r0]
    add lr, lr, #1
    add r0, r0, #4
    cmp r12, #0
    addgt r1, r3, r2, lsl #1
    addgt r1, r1, #0x300
    strgth r12, [r1, #0xbe]
    addgt r2, r2, #1
    cmp lr, #0x40
    blt L__ZN9CUtilGame25rebuildTeamTacticsCmdListEi__0215A118
    add r0, r5, r4
    strb r2, [r0, #0x3bb]
    cmp r2, #0x40
    ldmgefd sp!, {r3, r4, r5, pc}
    mov r0, r5
    mov r1, r4
    mov r3, #0x40
    bl _ZN9CUtilGame23clearTeamTacticsCmdListEiii
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi(void) {}
#else
extern "C" asm void _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    mov r10, r0
    mov r9, r1
    mov r8, r2
    str r3, [sp]
    bl _ZN9CUtilGame21getTeamTacticsContextEi
    str r0, [sp, #0xc]
    mov r0, r10
    mov r1, r9
    bl _ZN9CUtilGame24isUnitEligibleForTacticsEii
    str r0, [sp, #8]
    ldr r0, [sp, #0xc]
    add r1, r10, #0xbe
    add r1, r1, #0x300
    add r2, r10, r9
    cmp r0, #4
    ldrb r0, [r2, #0x3bb]
    add r11, r1, r9, lsl #7
    mov r5, #0
    str r0, [sp, #4]
    bne L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A1D4
    bl _Z20SetMatchCameraTargetii
    cmp r9, r0
    addne sp, sp, #0x10
    movne r0, r5
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A1D4:
    ldr r0, [sp, #0xc]
    cmp r0, #4
    beq L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A1F4
    ldr r0, [sp, #8]
    cmp r0, #0xa
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A1F4:
    ldr r0, [sp, #0xc]
    cmp r0, #0
    addeq sp, sp, #0x10
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [sp, #4]
    mov r7, #0
    cmp r0, #0
    cmpgt r0, #0
    ble L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2B4
    add r4, r10, r9, lsl #7
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A220:
    add r0, r4, r7, lsl #1
    add r0, r0, #0x300
    ldrh r6, [r0, #0xbe]
    ldr r2, [sp, #0xc]
    ldr r3, [sp, #8]
    mov r0, r10
    mov r1, r6
    bl _ZN9CUtilGame27isTacticsCmdValidForContextEii
    cmp r0, #0
    beq L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2A0
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame20isTeamTacticsFlagSetEii
    cmp r0, #0
    bne L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2A0
    ldr r0, [sp]
    cmp r0, #0
    beq L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A284
    mov r0, r10
    mov r1, r9
    mov r2, r6
    bl _ZN9CUtilGame19hasTeamTpForTacticsEii
    cmp r0, #0
    beq L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2A0
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A284:
    cmp r8, #0
    addne r0, r4, r7, lsl #1
    addne r0, r0, #0x300
    ldrneh r1, [r0, #0xbe]
    movne r0, r5, lsl #1
    add r5, r5, #1
    strneh r1, [r8, r0]
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2A0:
    ldr r0, [sp, #4]
    add r7, r7, #1
    cmp r7, r0
    add r11, r11, #2
    blt L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A220
L__ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi__0215A2B4:
    mov r0, r5
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame24selectDefaultTeamTacticsEi(void) {}
#else
extern "C" asm void _ZN9CUtilGame24selectDefaultTeamTacticsEi(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    movs r5, r2
    mov r7, r0
    mov r6, r1
    bpl L__ZN9CUtilGame24selectDefaultTeamTacticsEi__0215A2EC
    bl _ZN9CUtilGame18getTeamTacticsSlotEi
    movs r5, r0
    addmi sp, sp, #0x80
    movmi r0, #0
    ldmmifd sp!, {r3, r4, r5, r6, r7, pc}
L__ZN9CUtilGame24selectDefaultTeamTacticsEi__0215A2EC:
    add r4, sp, #0
    mov r0, r7
    mov r1, r6
    mov r2, r4
    mov r3, #0
    bl _ZN9CUtilGame27collectAvailableTacticsCmdsEiiPi
    mov r0, r5, lsl #1
    ldrh r0, [r4, r0]
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::setTeamTacticsSlot(int teamIdx, s8 slot)
{
    this->teamTacticsSlot[teamIdx] = slot;
}

s8 CUtilGame::getTeamTacticsSlot(int teamIdx)
{
    return this->teamTacticsSlot[teamIdx];
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame16startTeamTacticsEiii(void) {}
#else
extern "C" asm void _ZN9CUtilGame16startTeamTacticsEiii(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    cmp r3, #0
    add r0, r0, #0xc4
    beq L__ZN9CUtilGame16startTeamTacticsEiii__0215A36C
    add r4, r0, #0x400
    ldr lr, [r4, r1, lsl #3]
    mov r0, #1
    add r5, r4, r1, lsl #3
    mov r3, r0, lsl r2
    ldr r12, [r5, #4]
    orr r0, lr, r0, lsl r2
    str r0, [r4, r1, lsl #3]
    orr r0, r12, r3, asr #31
    str r0, [r5, #4]
    ldmfd sp!, {r3, r4, r5, pc}
L__ZN9CUtilGame16startTeamTacticsEiii__0215A36C:
    add r12, r0, #0x400
    mov r0, #1
    add lr, r12, r1, lsl #3
    mvn r0, r0, lsl r2
    ldmia lr, {r2, r3}
    and r2, r2, r0
    str r2, [r12, r1, lsl #3]
    and r0, r3, r0, asr #31
    str r0, [lr, #4]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

void CUtilGame::clearTeamTactics(int teamIdx, BOOL setAll)
{
    if (setAll)
    {
        *(u64 *)this->teamTacticsMask[teamIdx] = 0x00000000FFFFFFFFULL;
    }
    else
    {
        *(u64 *)this->teamTacticsMask[teamIdx] = 0ULL;
    }
}

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame20isTeamTacticsFlagSetEii(void) {}
#else
extern "C" asm void _ZN9CUtilGame20isTeamTacticsFlagSetEii(void)
{
    add r1, r0, r1, lsl #3
    mov r0, #1
    ldr r12, [r1, #0x4c4]
    mov r3, r0, lsl r2
    ldr r1, [r1, #0x4c8]
    and r2, r12, r0, lsl r2
    and r1, r1, r3, asr #31
    cmp r1, #0
    mov r1, #0
    cmpeq r2, #0
    moveq r0, r1
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN13STacticsState10getTeamIdxEv(void) {}
#else
extern "C" asm void _ZN13STacticsState10getTeamIdxEv(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r5, #1
    mov r1, r5
    mov r6, r0
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    ldrnesb r5, [r6, #2]
    bne L__ZN13STacticsState10getTeamIdxEv__0215A438
    mov r4, #2
    mov r0, r6
    mov r1, r4
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    beq L__ZN13STacticsState10getTeamIdxEv__0215A434
    ldrsb r0, [r6, #2]
    cmp r0, #0
    movne r5, #0
    b L__ZN13STacticsState10getTeamIdxEv__0215A438
L__ZN13STacticsState10getTeamIdxEv__0215A434:
    sub r5, r4, #3
L__ZN13STacticsState10getTeamIdxEv__0215A438:
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame19getTacticsStatBonusEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame19getTacticsStatBonusEP4Uniti(void)
{
    stmfd sp!, {r4, lr}
    mov r1, #1
    mov r4, r0
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    ldrnesb r0, [r4]
    ldmnefd sp!, {r4, pc}
    mov r0, r4
    mov r1, #2
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    ldrnesb r0, [r4, #1]
    moveq r0, #0
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti(void) {}
#else
extern "C" asm void _ZN9CUtilGame23getTacticsPowerModifierEP4Uniti(void)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame19getTacticsStatBonusEP4Uniti
    mov r1, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTacticsCmdInfoEm
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN13STacticsState13isPhaseActiveEi(void) {}
#else
extern "C" asm void _ZN13STacticsState13isPhaseActiveEi(void)
{
    cmp r1, #4
    mov r2, #1
    addls pc, pc, r1, lsl #2
    b L__ZN13STacticsState13isPhaseActiveEi__0215A528
L__ZN13STacticsState13isPhaseActiveEi__0215A4A4:
    b L__ZN13STacticsState13isPhaseActiveEi__0215A4E0
    b L__ZN13STacticsState13isPhaseActiveEi__0215A4B8
    b L__ZN13STacticsState13isPhaseActiveEi__0215A4CC
    b L__ZN13STacticsState13isPhaseActiveEi__0215A500
    b L__ZN13STacticsState13isPhaseActiveEi__0215A514
L__ZN13STacticsState13isPhaseActiveEi__0215A4B8:
    ldrb r0, [r0, #3]
    cmp r0, #1
    moveq r0, r2
    movne r0, #0
    bx lr
L__ZN13STacticsState13isPhaseActiveEi__0215A4CC:
    ldrb r0, [r0, #3]
    cmp r0, #2
    moveq r0, r2
    movne r0, #0
    bx lr
L__ZN13STacticsState13isPhaseActiveEi__0215A4E0:
    ldrb r1, [r0, #3]
    mov r0, #0
    cmp r1, #4
    bxhi lr
    mov r1, r2, lsl r1
    tst r1, #0x19
    movne r0, r2
    bx lr
L__ZN13STacticsState13isPhaseActiveEi__0215A500:
    ldrb r0, [r0, #3]
    cmp r0, #3
    moveq r0, r2
    movne r0, #0
    bx lr
L__ZN13STacticsState13isPhaseActiveEi__0215A514:
    ldrb r0, [r0, #3]
    cmp r0, #4
    moveq r0, r2
    movne r0, #0
    bx lr
L__ZN13STacticsState13isPhaseActiveEi__0215A528:
    mov r0, #0
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN13STacticsState12setDurationAEi(void) {}
#else
extern "C" asm void _ZN13STacticsState12setDurationAEi(void)
{
    ldr r2, =0x000003E7
    cmp r1, #1
    movlt r1, #1
    cmp r1, r2
    movgt r1, r2
    ldrb r2, [r0, #7]
    and r3, r1, #0x300
    mov r3, r3, asr #8
    and r2, r2, #0x3f
    orr r2, r2, r3, lsl #6
    strb r2, [r0, #7]
    strb r1, [r0, #5]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _ZN13STacticsState12setDurationBEi(void) {}
#else
extern "C" asm void _ZN13STacticsState12setDurationBEi(void)
{
    ldr r2, =0x000003E7
    cmp r1, #1
    movlt r1, #1
    cmp r1, r2
    movgt r1, r2
    ldrb r2, [r0, #7]
    and r3, r1, #0x300
    mov r3, r3, asr #8
    and r2, r2, #0xcf
    orr r2, r2, r3, lsl #4
    strb r2, [r0, #7]
    strb r1, [r0, #6]
    bx lr
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldr r5, [sp]
    cmp r5, #1
    ldreq r3, [sp, #4]
    addeq r1, r0, r3
    ldreqsb r2, [r1, #4]
    ldrne r3, [sp, #4]
    addne r1, r0, r3
    ldrnesb r2, [r1, #7]
    ldrb r1, [r0, #0x11]
    ldrb r0, [r0, #0x10]
    cmp r0, r1
    bne L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A630
    b L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A654
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A630:
    bls L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A648
    cmp r5, #2
    bne L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A640
    b L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A654
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A640:
    sub r0, r0, r1
    b L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A664
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A648:
    bhs L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A66C
    cmp r5, #1
    bne L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A660
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A654:
    cmp r3, #0
    mvnne r2, #0
    b L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A66C
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A660:
    sub r0, r1, r0
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A664:
    cmp r3, r0
    mvngt r2, #0
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A66C:
    cmp r2, #0
    movlt r0, #0
    blt L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A690
    mov r0, r2
    bl _Z7GetUniti
    cmp r0, #0
    moveq r0, #0
    beq L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A690
    bl _ZN4Unit12getRawUnitIdEv
L__Z24ScriptCondBallHolderUnitP18CSceneScriptThreadP12SScriptEvent__0215A690:
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCondEncountResultP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCondEncountResultP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    cmp r4, #0
    beq L__Z23ScriptCondEncountResultP18CSceneScriptThreadP12SScriptEvent__0215A720
    ldr r1, [sp]
    cmp r1, #1
    ldreqsh r0, [r0]
    ldrnesh r0, [r0, #2]
    str r0, [r4]
L__Z23ScriptCondEncountResultP18CSceneScriptThreadP12SScriptEvent__0215A720:
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z27ScriptCondEncountWinnerSideP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z27ScriptCondEncountWinnerSideP18CSceneScriptThreadP12SScriptEvent(void)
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
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r1, r5
    mov r7, r0
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    bne L__Z27ScriptCondEncountWinnerSideP18CSceneScriptThreadP12SScriptEvent__0215A7BC
    mov r5, #2
    mov r0, r7
    mov r1, r5
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    moveq r5, r4
L__Z27ScriptCondEncountWinnerSideP18CSceneScriptThreadP12SScriptEvent__0215A7BC:
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x80
    add r4, sp, #0
    mov r5, r0
    mov r7, r1
    mov r6, r2
    mov r0, r4
    mov r1, #0
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r5
    mov r1, r7
    mov r2, r4
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r7, #0xb]
    mov r5, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r2, [r7, #0xb]
    strb r5, [r7, #0xa]
    str r0, [r7, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    mov r1, r5
    mov r4, r0
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    beq L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A84C
    ldrsb r0, [r4, #4]
    b L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A864
L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A84C:
    mov r0, r4
    mov r1, #2
    bl _ZN13EncountRecord17matchesResultSideEi
    cmp r0, #0
    beq L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A86C
    ldrsb r0, [r4, #7]
L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A864:
    bl _Z21GetUnitPitchSideByIdxi
    add r5, r0, #1
L__Z25ScriptCondEncountUnitSideP18CSceneScriptThreadP12SScriptEvent__0215A86C:
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent(void)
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
    strb r2, [r6, #0xb]
    strb r4, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldr r1, [sp]
    cmp r1, #1
    beq L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A8F8
    cmp r1, #2
    beq L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A904
    b L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A91C
L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A8F8:
    ldrb r1, [r0, #0x11]
    ldrb r0, [r0, #0x10]
    b L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A90C
L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A904:
    ldrb r1, [r0, #0x10]
    ldrb r0, [r0, #0x11]
L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A90C:
    cmp r0, r1
    subhi r0, r0, r1
    addhi r4, r0, #1
    b L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A930
L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A91C:
    ldrb r1, [r0, #0x10]
    ldrb r0, [r0, #0x11]
    subs r0, r1, r0
    rsbmi r0, r0, #0
    add r4, r0, #2
L__Z24ScriptCondEncountCmdUsedP18CSceneScriptThreadP12SScriptEvent__0215A930:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    sub sp, sp, #0x80
    add r6, sp, #0
    mov r7, r0
    mov r8, r2
    mov r4, #0
    mov r5, r1
    mov r0, r6
    mov r1, r4
    mov r2, #0x80
    bl MI_CpuFill8
    mov r0, r7
    mov r1, r5
    mov r2, r6
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    mov r1, #1
    ldrsb r2, [r5, #0xb]
    strb r1, [r5, #0xa]
    ldr r6, =gUtilGame
    add r1, r2, #1
    strb r1, [r5, #0xb]
    str r0, [r5, #4]
    ldr r0, [r6]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldr r1, [sp]
    mov r5, r0
    cmp r1, #0
    bne L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215A9DC
    ldrsb r1, [r5, #4]
    ldr r0, [r6]
    mov r2, r4
    bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
    mov r6, r0
    ldrsb r0, [r5, #4]
    mov r1, r4
    bl _Z18FindActiveUnitByNoti
    b L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215A9F0
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215A9DC:
    mov r0, r7
    bl _Z25FindActiveUnitByScriptArgPvi
    mov r6, r0
    ldr r0, [sp]
    bl _Z7GetUniti
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215A9F0:
    ldr r1, [sp, #4]
    mov r4, r0
    cmp r1, #0
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA0C
    mov r0, r7
    bl _Z25FindActiveUnitByScriptArgPvi
    b L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA20
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA0C:
    ldr r0, =gUtilGame
    ldrsb r1, [r5, #7]
    ldr r0, [r0]
    mov r2, #0
    bl _ZN9CUtilGame20getUnitFieldPosByIdxEii
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA20:
    mov r7, r0
    cmp r4, #0
    ldrb r5, [r6, #0x1a]
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA74
    mov r0, r4
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA74
    ldrb r0, [r6, #0x1d]
    cmp r0, #7
    bne L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA74
    ldrb r0, [r6, #0x1a]
    cmp r0, #1
    cmpne r0, #7
    moveq r0, #0
    streqb r0, [r6, #0x1a]
    ldrb r0, [r6, #0x1a]
    cmp r0, #3
    cmpne r0, #5
    moveq r0, #4
    streqb r0, [r6, #0x1a]
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AA74:
    ldr r4, =gUtilGame
    ldmia r7, {r2, r3}
    ldr r0, [r4]
    mov r1, r6
    bl _ZN9CUtilGame25getRelativeDirectionToPosEP18SUnitFieldPresencell
    strb r5, [r6, #0x1a]
    add r5, r0, #1
    ldr r0, [r4]
    cmp r0, #0
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AAD4
    bl _ZN9CUtilGame17isMatchHudVisibleEv
    cmp r0, #0
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AAD4
    ldr r0, [r4]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    cmp r0, #0
    beq L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AAD4
    bl _ZN13STacticsState10getTeamIdxEv
    bl _Z10IsUserTeami
    cmp r0, #0
    addeq r0, r5, #4
    moveq r1, r0, lsr #0x1f
    rsbeq r0, r1, r0, lsl #29
    addeq r5, r1, r0, ror #29
L__Z26ScriptCondUnitOnFieldCheckP18CSceneScriptThreadP12SScriptEvent__0215AAD4:
    cmp r8, #0
    strne r5, [r8]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondEncountTypeMatchP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondEncountTypeMatchP18CSceneScriptThreadP12SScriptEvent(void)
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
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrb r0, [r0, #0x12]
    tst r0, #8
    moveq r5, r4
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldrb r3, [r0, #0x11]
    ldrb r2, [r0, #0x10]
    cmp r2, r3
    ldreq r1, [sp, #4]
    addeq r1, r1, #1
    streq r1, [sp, #4]
    beq L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC30
    bls L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC0C
    ldr r1, [sp]
    cmp r1, #2
    ldreq r1, [sp, #4]
    addeq r1, r1, #1
    streq r1, [sp, #4]
    ldrne r1, [sp, #4]
    addne r1, r1, r3
    b L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC2C
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC0C:
    bhs L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC30
    ldr r1, [sp]
    cmp r1, #1
    ldreq r1, [sp, #4]
    addeq r1, r1, #1
    streq r1, [sp, #4]
    ldrne r1, [sp, #4]
    addne r1, r1, r2
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC2C:
    strne r1, [sp, #4]
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC30:
    ldr r2, [sp, #4]
    cmp r2, #3
    bge L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC54
    ldr r1, [sp]
    add r0, r0, r2
    cmp r1, #1
    ldreqsb r5, [r0, #4]
    ldrnesb r5, [r0, #7]
    b L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC58
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC54:
    mvn r5, #0
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC58:
    cmp r5, #0
    movlt r5, #0
    blt L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC7C
    mov r0, r5
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC7C
    bl _ZN4Unit12getRawUnitIdEv
    mov r5, r0
L__Z24ScriptCondUnitPossessionP18CSceneScriptThreadP12SScriptEvent__0215AC7C:
    cmp r4, #0
    strne r5, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r1, =gUtilGame
    add r3, r3, #1
    strb r3, [r6, #0xb]
    strb r2, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame23getCurrentEncountRecordEv
    ldr r1, [sp]
    cmp r1, #1
    beq L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD08
    cmp r1, #2
    beq L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD14
    b L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD2C
L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD08:
    ldrb r1, [r0, #0x11]
    ldrb r0, [r0, #0x10]
    b L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD1C
L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD14:
    ldrb r1, [r0, #0x10]
    ldrb r0, [r0, #0x11]
L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD1C:
    cmp r0, r1
    subls r0, r0, #1
    subhi r0, r1, #1
    b L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD48
L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD2C:
    ldrb r1, [r0, #0x10]
    ldrb r0, [r0, #0x11]
    smulbb r1, r1, r0
    mov r0, r1, asr #1
    add r0, r1, r0, lsr #30
    mov r0, r0, asr #2
    mov r0, r0, lsl #1
L__Z24ScriptCondEncountCmdTypeP18CSceneScriptThreadP12SScriptEvent__0215AD48:
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondTacticsActiveAP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondTacticsActiveAP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x80
    mov r6, r2
    add r2, sp, #0
    mov r4, r1
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r4, #0xb]
    mov r5, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r2, [r4, #0xb]
    strb r5, [r4, #0xa]
    str r0, [r4, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    mov r1, r5
    mov r4, r0
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    bne L__Z24ScriptCondTacticsActiveAP18CSceneScriptThreadP12SScriptEvent__0215ADC8
    mov r5, #2
    mov r0, r4
    mov r1, r5
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    moveq r5, #0
L__Z24ScriptCondTacticsActiveAP18CSceneScriptThreadP12SScriptEvent__0215ADC8:
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondTacticsActiveBP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondTacticsActiveBP18CSceneScriptThreadP12SScriptEvent(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    sub sp, sp, #0x80
    mov r6, r2
    add r2, sp, #0
    mov r4, r1
    bl _ZN18CSceneScriptThread17evaluateArgumentsEP12SScriptEventP15UScriptVariable
    ldrsb r2, [r4, #0xb]
    mov r5, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r2, [r4, #0xb]
    strb r5, [r4, #0xa]
    str r0, [r4, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame21getActiveTacticsStateEv
    mov r1, #3
    mov r4, r0
    bl _ZN13STacticsState13isPhaseActiveEi
    cmp r0, #0
    bne L__Z24ScriptCondTacticsActiveBP18CSceneScriptThreadP12SScriptEvent__0215AE48
    mov r0, r4
    mov r1, #4
    bl _ZN13STacticsState13isPhaseActiveEi
    mov r5, #2
    cmp r0, #0
    moveq r5, #0
L__Z24ScriptCondTacticsActiveBP18CSceneScriptThreadP12SScriptEvent__0215AE48:
    cmp r6, #0
    strne r5, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r0, [sp]
    cmp r0, #0
    bne L__Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent__0215AECC
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame23updateShootBattleStateAEv
    b L__Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent__0215AED8
L__Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent__0215AECC:
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame23updateShootBattleStateBEv
L__Z26ScriptCondShootBattleStateP18CSceneScriptThreadP12SScriptEvent__0215AED8:
    cmp r4, #0
    movne r0, #1
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent(void)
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
    mov r4, #1
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #4]
    strb r4, [r7, #0xa]
    add r0, r1, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp]
    cmp r0, #0
    bne L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AF90
    ldr r0, =gUtilGame
    mov r1, r5
    ldr r0, [r0]
    bl _ZN9CUtilGame18getEventPacketDataEi
    ldr r1, =gFieldEnvData
    ldr r2, [r0, #4]
    ldr r0, [r1, #0xd8]
    cmp r2, r0
    strgt r5, [sp]
    ldr r0, =gUtilGame
    strle r4, [sp]
    ldr r1, [sp]
    ldr r0, [r0]
    bl _ZN9CUtilGame18getTeamOnPitchSideEi
    b L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFA8
L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AF90:
    cmp r0, #1
    bne L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFA0
    bl _Z14GetUserTeamIdxv
    b L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFA8
L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFA0:
    bl _Z14GetUserTeamIdxv
    eor r0, r0, #1
L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFA8:
    str r0, [sp]
    ldr r0, =gUtilGame
    ldr r1, [sp]
    ldr r0, [r0]
    bl _ZN9CUtilGame18findTeamGoalkeeperEi
    cmp r0, #0
    mov r1, #0
    beq L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFD0
    bl _ZN4Unit12getRawUnitIdEv
    mov r1, r0
L__Z25ScriptCondScoreComparisonP18CSceneScriptThreadP12SScriptEvent__0215AFD0:
    cmp r6, #0
    strne r1, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondUserScoreCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondUserScoreCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    bl _Z14GetUserTeamIdxv
    mov r1, r0
    ldr r0, =gUtilGame
    mov r2, r4
    ldr r0, [r0]
    bl _ZN9CUtilGame21hasActiveShootOrEventEii
    cmp r5, #0
    strne r0, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r0, [sp]
    cmp r0, #1
    bne L__Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent__0215B0D4
    bl _Z14GetUserTeamIdxv
    ldr r1, =gMatchBattleCtrl
    b L__Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent__0215B0E0
L__Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent__0215B0D4:
    bl _Z14GetUserTeamIdxv
    ldr r1, =gMatchBattleCtrl
    eor r0, r0, #1
L__Z23ScriptCondOppScoreCheckP18CSceneScriptThreadP12SScriptEvent__0215B0E0:
    ldrb r0, [r1, r0]
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r0, [sp]
    cmp r0, #1
    bne L__Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent__0215B168
    bl _Z14GetUserTeamIdxv
    ldr r2, [sp, #4]
    ldr r1, =gMatchBattleCtrl
    b L__Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent__0215B178
L__Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent__0215B168:
    bl _Z14GetUserTeamIdxv
    ldr r2, [sp, #4]
    ldr r1, =gMatchBattleCtrl
    eor r0, r0, #1
L__Z24ScriptCondScoreDiffCheckP18CSceneScriptThreadP12SScriptEvent__0215B178:
    strb r2, [r1, r0]
    mov r0, #1
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondMatchHalfCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondMatchHalfCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    cmp r5, #0
    strne r1, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z25ScriptCondMatchTimerCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z25ScriptCondMatchTimerCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r1, =gMatchFrameTimer
    ldr r2, [sp]
    ldr r0, =0x00000708
    ldrh r1, [r1, #0xc0]
    mul r0, r2, r0
    bl _s32_div_f
    mov r1, r0
    ldr r0, =gUtilGame
    str r1, [sp]
    ldr r0, [r0]
    bl _ZN9CUtilGame18setMatchTimerParamEi
    cmp r4, #0
    strne r5, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    mov r3, #1
    ldr r1, =gGameData
    add r2, r2, #1
    strb r2, [r6, #0xb]
    strb r3, [r6, #0xa]
    str r0, [r6, #4]
    ldrb r0, [r1, #0x8f]
    cmp r0, #2
    bls L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364
    cmp r0, #3
    blo L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B30C
    cmp r0, #5
    movls r3, #2
    bls L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364
L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B30C:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #6
    blo L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B328
    cmp r0, #8
    movls r3, #3
    bls L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364
L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B328:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #9
    blo L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B344
    cmp r0, #0xb
    movls r3, #4
    bls L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364
L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B344:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #0xc
    blo L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B360
    cmp r0, #0xe
    movls r3, #5
    bls L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364
L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B360:
    mvn r3, #0
L__Z23ScriptCondBallZoneCheckP18CSceneScriptThreadP12SScriptEvent__0215B364:
    cmp r4, #0
    strne r3, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldr r0, [sp]
    cmp r0, #1
    bne L__Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent__0215B3E8
    bl _Z14GetUserTeamIdxv
    ldr r2, =gUtilGame
    mov r1, r0
    b L__Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent__0215B3F4
L__Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent__0215B3E8:
    bl _Z14GetUserTeamIdxv
    ldr r2, =gUtilGame
    eor r1, r0, #1
L__Z24ScriptCondTeamFeverCheckP18CSceneScriptThreadP12SScriptEvent__0215B3F4:
    ldr r0, [r2]
    bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    mov r5, #1
    ldrsb r1, [r7, #0xb]
    str r0, [r7, #4]
    strb r5, [r7, #0xa]
    add r0, r1, #1
    strb r0, [r7, #0xb]
    ldr r0, [sp, #4]
    cmp r0, #1
    bne L__Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent__0215B498
    bl _Z14GetUserTeamIdxv
    ldr r2, [sp]
    mov r1, r0
    ldr r0, =gUtilGame
    cmp r2, #0
    moveq r5, r4
    mov r2, r5
    ldr r0, [r0]
    b L__Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent__0215B4BC
L__Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent__0215B498:
    bl _Z14GetUserTeamIdxv
    ldr r1, [sp]
    mov r3, r0
    cmp r1, #0
    ldr r0, =gUtilGame
    moveq r5, r4
    ldr r0, [r0]
    mov r2, r5
    eor r1, r3, #1
L__Z23ScriptCondTeamGoalCheckP18CSceneScriptThreadP12SScriptEvent__0215B4BC:
    bl _ZN9CUtilGame15setTeamGoalFlagEih
    cmp r6, #0
    movne r0, #1
    strne r0, [r6]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondUnitStaminaCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondUnitStaminaCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    bl _ZN9CUtilGame20getActiveEventRecordEv
    cmp r0, #0
    beq L__Z26ScriptCondUnitStaminaCheckP18CSceneScriptThreadP12SScriptEvent__0215B55C
    ldrsh r0, [r0, #4]
    bl _Z7GetUniti
    cmp r0, #0
    beq L__Z26ScriptCondUnitStaminaCheckP18CSceneScriptThreadP12SScriptEvent__0215B55C
    bl _ZN4Unit12getRawUnitIdEv
    mov r4, r0
L__Z26ScriptCondUnitStaminaCheckP18CSceneScriptThreadP12SScriptEvent__0215B55C:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
extern "C" void _Z26ScriptCondTeamControlCheckP18CSceneScriptThreadP12SScriptEvent(void) {}
#else
extern "C" asm void _Z26ScriptCondTeamControlCheckP18CSceneScriptThreadP12SScriptEvent(void)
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
    ldrsb r2, [r6, #0xb]
    mov r7, #1
    ldr r1, =gUtilGame
    add r2, r2, #1
    strb r2, [r6, #0xb]
    strb r7, [r6, #0xa]
    str r0, [r6, #4]
    ldr r0, [r1]
    bl _ZN9CUtilGame20getActiveEventRecordEv
    cmp r0, #0
    beq L__Z26ScriptCondTeamControlCheckP18CSceneScriptThreadP12SScriptEvent__0215B5F0
    ldrb r0, [r0, #6]
    bl _Z10IsUserTeami
    mov r4, r7
    cmp r0, #0
    moveq r4, #2
L__Z26ScriptCondTeamControlCheckP18CSceneScriptThreadP12SScriptEvent__0215B5F0:
    cmp r5, #0
    strne r4, [r5]
    mov r0, #1
    add sp, sp, #0x80
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif
