// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern u8 gGameData[];
extern u8 gWirelessUtil[];
extern u8 gFieldAreaRects[];

extern "C" {
void _ZN4Unit14clearWaypointsEv(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame21isMatchStoppedOrEventEv(void);
void _ZN9CUtilGame22getUnitThinkActionDataEP4Unit(void);
void _s32_div_f(void);
void _Z14GetUnitTeamIdxi(void);
void _Z14GetUserTeamIdxv(void);
void _Z16ScreenToFieldPosiiPlS_(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18FindActiveUnitByNoti(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z18IsAngleWithinRangettt(void);
void _Z19GetTeamByWirelessIdi(void);
void _Z20IsPointInsideGoalBoxll(void);
void _Z23GetTeamCurrentGoalScorei(void);
void _Z7GetUniti(void);
void _ZN12CBallPhysics13getStepLengthEv(void);
void _ZN13CWirelessUtil21getConnectedAidBitmapEv(void);
void _ZN13SFieldEnvData12hasPitchWallEi(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit10isHomeSideEv(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit13setFieldStateEht(void);
void _ZN4Unit19getFieldActionParamEv(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN6Random5RandBEm(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame15stepEventReplayEv(void);
void _ZN9CUtilGame16getEventRecordAtEii(void);
void _ZN9CUtilGame16getFieldAreaRectEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16isUnitStaminaLowEP4Unit(void);
void _ZN9CUtilGame16updateFieldUnitsEii(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17getMatchCalcParamEi(void);
void _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv(void);
void _ZN9CUtilGame18onGoalScoreUpdatedEi(void);
void _ZN9CUtilGame18setEventRecordHeadEii(void);
void _ZN9CUtilGame18setUnitActionStateEP4Unitiiii(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii(void);
void _ZN9CUtilGame19isTeamKeeperEnabledEi(void);
void _ZN9CUtilGame19onFeverGaugeChangedEii(void);
void _ZN9CUtilGame20getLatestEventRecordEi(void);
void _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit(void);
void _ZN9CUtilGame21resetBallPhysicsStateEP9BallState(void);
void _ZN9CUtilGame21stepBallFlightPhysicsEP9BallState(void);
void _ZN9CUtilGame22isEncountCheckDisabledEv(void);
void _ZN9CUtilGame22turnAngleWithSpeedCostEiiPl(void);
void _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh(void);
void _ZN9CUtilGame22updateMatchFeverTimersEv(void);
void _ZN9CUtilGame24isTeamFeverTimerPositiveEi(void);
void _ZN9CUtilGame27triggerGoalCelebrationEventEP4Uniti(void);
}

int CUtilGame::getEventRecordCount(u8 teamIdx)
{
    return this->eventRecordHead[teamIdx];
}

int CUtilGame::getGoalHistoryHead(int teamIdx)
{
    return this->goalHistoryHead[teamIdx];
}

#ifdef NONMATCHING
int CUtilGame::getGoalHistoryCount(int teamIdx)
{
    (void)teamIdx;
    return 0;
}
#else
asm int CUtilGame::getGoalHistoryCount(int teamIdx)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    mov r10, r0
    mov r9, r1
    add r1, r10, r9, lsl #2
    ldr r0, [r1, #0x1dc]
    cmp r0, #0
    movlt r0, #0
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r8, [r1, #0x1cc]
    add r0, r0, #0x20
    sub r0, r0, r8
    add r0, r0, #1
    mov r1, r0, lsr #0x1f
    rsb r0, r1, r0, lsl #27
    adds r5, r1, r0, ror #27
    moveq r5, #0x20
    mov r6, #0
    mov r7, r6
    cmp r5, #0
    ble gghc_L1
    mov r4, r6
gghc_L0:
    cmp r8, #0x20
    movge r8, r4
    mov r0, r10
    mov r1, r9
    mov r2, r8
    bl _ZN9CUtilGame16getEventRecordAtEii
    cmp r0, #0
    ldrneb r0, [r0, #8]
    add r7, r7, #1
    add r8, r8, #1
    cmpne r0, #0xd
    cmpne r0, #0xc
    addne r6, r6, #1
    cmp r7, r5
    blt gghc_L0
gghc_L1:
    mov r0, r6
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::setEventRecordHead(int teamIdx, int headIdx)
{
    (void)teamIdx; (void)headIdx;
    return FALSE;
}
#else
asm BOOL CUtilGame::setEventRecordHead(int teamIdx, int headIdx)
{
    cmp r2, #0x40
    movhs r0, #0
    bxhs lr
    add r12, r0, r1, lsl #2
    str r2, [r12, #0x1d4]
    cmp r2, #0
    ldreq r3, [r12, #0x1cc]
    cmneq r3, #1
    moveq r0, #0
    streq r0, [r12, #0x1cc]
    beq serh_L0
    add r3, r0, r1, lsl #2
    ldr r0, [r3, #0x1cc]
    cmp r2, r0
    addeq r0, r2, #1
    moveq r1, r0, lsr #0x1f
    rsbeq r0, r1, r0, lsl #27
    addeq r0, r1, r0, ror #27
    streq r0, [r3, #0x1cc]
serh_L0:
    mov r0, #1
    bx lr
}
#endif

#ifdef NONMATCHING
void *CUtilGame::allocNextEventRecord(int teamIdx)
{
    (void)teamIdx;
    return NULL;
}
#else
asm void *CUtilGame::allocNextEventRecord(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    mov r4, r1
    add r2, r5, r4, lsl #2
    ldr r2, [r2, #0x1d4]
    add r2, r2, #1
    mov r3, r2, lsr #0x1f
    rsb r2, r3, r2, lsl #27
    add r2, r3, r2, ror #27
    bl _ZN9CUtilGame18setEventRecordHeadEii
    add r0, r5, r4, lsl #2
    ldr r2, [r0, #0x1d4]
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame16getEventRecordAtEii
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
MatchEventSyncRecord *CUtilGame::getActiveEventRecord(void)
{
    return NULL;
}
#else
asm MatchEventSyncRecord *CUtilGame::getActiveEventRecord(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r4, #0
    mov r6, r0
    mov r1, r4
    bl _ZN9CUtilGame20getLatestEventRecordEi
    mov r5, r0
    mov r0, r6
    mov r1, #1
    bl _ZN9CUtilGame20getLatestEventRecordEi
    cmp r5, #0
    cmpeq r0, #0
    moveq r0, r4
    ldmeqfd sp!, {r4, r5, r6, pc}
    cmp r5, #0
    beq gaer_L0
    cmp r0, #0
    moveq r0, r5
    ldmeqfd sp!, {r4, r5, r6, pc}
gaer_L0:
    cmp r5, #0
    bne gaer_L1
    cmp r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
gaer_L1:
    ldrb r2, [r0, #8]
    ldrb r1, [r5, #8]
    cmp r1, r2
    movhi r0, r5
    ldmhifd sp!, {r4, r5, r6, pc}
    ldmlofd sp!, {r4, r5, r6, pc}
    ldr r2, [r5]
    ldr r1, [r0]
    cmp r2, r1
    movls r5, r0
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

void *CUtilGame::getLatestEventRecord(int teamIdx)
{
    return getEventRecordAt(teamIdx, this->eventRecordHead[teamIdx]);
}

void *CUtilGame::getEventRecordAt(int teamIdx, int idx)
{
    if ((u32)idx >= 0x20) {
        return NULL;
    }
    if (teamIdx == 1) {
        idx += 0x20;
    }
    return (u8 *)this->matchEventBuf + (idx << 4);
}

u8 CUtilGame::getTeamScore(int teamIdx)
{
    return this->teamScores[teamIdx];
}

u8 CUtilGame::getTeamPkScore(int teamIdx)
{
    return this->teamPkScores[teamIdx];
}

#ifdef NONMATCHING
void CUtilGame::updatePkTurnState(void)
{

}
#else
asm void CUtilGame::updatePkTurnState(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    mov r0, #0
    bl _Z23GetTeamCurrentGoalScorei
    strb r0, [r4, #0x320]
    mov r0, #1
    bl _Z23GetTeamCurrentGoalScorei
    strb r0, [r4, #0x321]
    add r0, r4, #0x164
    add r1, r4, #0x17c
    mov r2, #0x18
    bl MI_CpuCopy8
    ldr r3, [r4, #0x164]
    ldr r2, [r4, #0x168]
    ldr r1, [r4, #0x1d4]
    ldr r0, [r4, #0x1d8]
    strb r3, [r4, #0x322]
    strb r2, [r4, #0x323]
    str r1, [r4, #0x1dc]
    str r0, [r4, #0x1e0]
    ldmfd sp!, {r4, pc}
}
#endif

void CUtilGame::markEventSynced(BOOL dirty)
{
    this->goalHistoryDirty = (u8)dirty;
}

BOOL CUtilGame::isGoalHistoryDirty(void)
{
    return this->goalHistoryDirty;
}

int CUtilGame::getTeamOnPitchSide(int sideIdx)
{
    if (sideIdx == 0) {
        return gGameData[0x9A];
    }
    return gGameData[0x9A] == 0 ? 1 : 0;
}

int CUtilGame::getTeamPitchSide(int teamIdx)
{
    return IsTeamAttackingTop(teamIdx);
}

#ifdef NONMATCHING
void CUtilGame::clearShootMissAndRestoreState(void)
{
    this->shootMissSubState = 0;
    this->shootMissReason = 0;
    if (isMatchStoppedOrEvent() == 0x0D) {
        setMatchPlayState((u8)this->prevPlayState);
    }
}
#else
asm void CUtilGame::clearShootMissAndRestoreState(void)
{
    stmfd sp!, {r4, lr}
    mov r4, r0
    mov r1, #0
    str r1, [r4, #0x1c0]
    str r1, [r4, #0x1bc]
    bl _ZN9CUtilGame21isMatchStoppedOrEventEv
    cmp r0, #0xd
    ldmnefd sp!, {r4, pc}
    ldr r1, [r4, #0x1b4]
    mov r0, r4
    bl _ZN9CUtilGame17setMatchPlayStateEh
    ldmfd sp!, {r4, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setShootMissReasonAndPause(int reason, int subState)
{
    (void)reason; (void)subState;
}
#else
asm void CUtilGame::setShootMissReasonAndPause(int reason, int subState)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r4, r1
    mov r7, r0
    mov r6, r2
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r5, r0
    mov r0, r4
    bl _Z18InvalidateFieldPosPv
    ldrb r0, [r5, #0x10]
    tst r0, #0x10
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    movne r6, #1
    mov r0, r7
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    cmpeq r6, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
    ldrb r0, [r5, #0x10]
    tst r0, #0x10
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    beq ssmr_L0
    mov r0, r5
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne ssmr_L0
    ldr r1, [r5]
    mov r0, #1
    str r1, [r4]
    ldr r1, [r5, #4]
    str r1, [r4, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
ssmr_L0:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isBallTrajectoryNearUnit(Unit *unit, fx32 x, fx32 y)
{
    (void)unit; (void)x; (void)y;
    return FALSE;
}
#else
asm BOOL CUtilGame::isBallTrajectoryNearUnit(Unit *unit, fx32 x, fx32 y)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r5, r1
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r4, r0
    mov r0, r6
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne ibtn_L1
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq ibtn_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq ibtn_L1
ibtn_L0:
    ldr r2, [r5]
    ldr r0, =gBall
    ldr r1, [r5, #4]
    str r2, [r0]
    str r1, [r0, #4]
    ldrb r0, [r4, #0x10]
    orr r0, r0, #0x10
    strb r0, [r4, #0x10]
    ldrsb r0, [r4, #0xc]
    bl _Z14GetUnitTeamIdxi
    mov r1, r0
    mov r0, r6
    bl _ZN9CUtilGame19onFeverGaugeChangedEii
    mov r1, #1
    mov r0, r6
    mov r2, r1
    bl _ZN9CUtilGame16updateFieldUnitsEii
    ldmfd sp!, {r4, r5, r6, pc}
ibtn_L1:
    mov r0, r6
    bl _ZN9CUtilGame15stepEventReplayEv
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::checkBallPassInterception(Unit *unit)
{
    (void)unit;
    return FALSE;
}
#else
asm BOOL CUtilGame::checkBallPassInterception(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x30
    ldr r3, =gBall
    mov r9, r0
    ldr r0, [r3, #0x48]
    mov r7, r1
    mov r8, r2
    bl _Z7GetUniti
    mov r10, r0
    mov r5, #0
    mov r0, r9
    sub r6, r5, #0x80000001
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    addne sp, sp, #0x30
    movne r0, r5
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r8, #0
    beq cbpi_L0
    mov r0, r8
    bl _Z18InvalidateFieldPosPv
cbpi_L0:
    cmp r7, #0
    cmpne r10, #0
    addeq sp, sp, #0x30
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r4, [r7, #0x84]
    cmp r4, #0
    addeq sp, sp, #0x30
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    addeq sp, sp, #0x30
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1b]
    cmp r0, #0
    mov r0, r7
    bne cbpi_L1
    bl _ZN4Unit10isHomeSideEv
    cmp r0, #0
    bne cbpi_L2
    add sp, sp, #0x30
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
cbpi_L1:
    bl _ZN4Unit10getTeamIdxEv
    mov r7, r0
    bl _Z14GetUserTeamIdxv
    cmp r7, r0
    addne sp, sp, #0x30
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
cbpi_L2:
    ldr r1, [r10, #0x84]
    ldr r2, [r10, #0x84]
    ldr r0, [r4]
    ldr r1, [r1]
    ldr r2, [r2, #4]
    subs r1, r0, r1
    ldr r0, [r4, #4]
    rsbmi r1, r1, #0
    subs r2, r0, r2
    rsbmi r2, r2, #0
    cmp r2, #0xc8000
    cmple r1, #0xc8000
    addgt sp, sp, #0x30
    movgt r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r9
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, #0xc8000
    addgt sp, sp, #0x30
    mov r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r2, sp, #0xc
    add r3, sp, #8
    mov r1, r0
    bl _Z16ScreenToFieldPosiiPlS_
    ldr r0, [r10, #0x84]
    ldr r1, [r4, #4]
    ldmia r0, {r2, r3}
    ldr r0, [r4]
    mov r7, #1
    str r0, [sp, #0x10]
    str r1, [sp, #0x14]
    str r2, [sp, #0x18]
    str r3, [sp, #0x1c]
    add r11, sp, #0x10
    add r10, sp, #0
    b cbpi_L15
cbpi_L3:
    cmp r7, #4
    addls pc, pc, r7, lsl #2
    b cbpi_L12
cbpi_L4:
    b cbpi_L12
    b cbpi_L5
    b cbpi_L8
    b cbpi_L7
    b cbpi_L9
cbpi_L5:
    ldr r0, [sp, #0xc]
    ldr r2, [sp, #8]
    add r1, r0, #0x100000
cbpi_L6:
    str r0, [sp, #0x20]
    str r2, [sp, #0x24]
    str r1, [sp, #0x28]
    b cbpi_L11
cbpi_L7:
    ldr r0, [sp, #0xc]
    ldr r2, [sp, #8]
    add r1, r0, #0x100000
    add r2, r2, #0xc0000
    b cbpi_L6
cbpi_L8:
    ldr r1, [sp, #8]
    ldr r0, [sp, #0xc]
    add r2, r1, #0xc0000
    b cbpi_L10
cbpi_L9:
    ldr r1, [sp, #8]
    ldr r0, [sp, #0xc]
    add r2, r1, #0xc0000
    add r0, r0, #0x100000
cbpi_L10:
    str r0, [sp, #0x20]
    str r1, [sp, #0x24]
    str r0, [sp, #0x28]
cbpi_L11:
    str r2, [sp, #0x2c]
cbpi_L12:
    mov r0, r11
    add r1, sp, #0x20
    mov r2, r10
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    beq cbpi_L14
    mov r0, r9
    mov r1, r4
    mov r2, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r5, #0
    beq cbpi_L13
    cmp r0, r6
    bge cbpi_L14
cbpi_L13:
    ldr r1, [sp]
    mov r5, r7
    str r1, [r8]
    ldr r1, [sp, #4]
    mov r6, r0
    str r1, [r8, #4]
cbpi_L14:
    add r7, r7, #1
cbpi_L15:
    cmp r7, #5
    blt cbpi_L3
    mov r0, r5
    add sp, sp, #0x30
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isBallApproachingUnit(Unit *unit)
{
    (void)unit;
    return FALSE;
}
#else
asm BOOL CUtilGame::isBallApproachingUnit(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x10
    movs r10, r1
    ldr r1, [r10, #0x88]
    str r0, [sp]
    ldrb r0, [r1, #0x84]
    str r2, [sp, #4]
    mov r4, #0
    add r5, r0, #1
    beq ibau_L0
    movs r0, r2
    bne ibau_L1
ibau_L0:
    add sp, sp, #0x10
    mov r0, #0x80000000
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
ibau_L1:
    ldrsh r0, [r1, #0x86]
    ldr r1, [r10, #0x84]
    cmp r5, r0
    ldrh r0, [r1, #0x18]
    str r0, [sp, #8]
    ldmia r1, {r0, r1}
    bgt ibau_L3
    mvn r11, #0x80000000
ibau_L2:
    ldr r3, [r10, #0x88]
    ldrsh r2, [r3, #0x86]
    cmp r5, r2
    ldreq r2, [sp, #4]
    ldmeqia r2, {r6, r7}
    addne r2, r3, #0x34
    addne r3, r2, r5, lsl #3
    ldmneia r3, {r6, r7}
    sub r8, r6, r0
    sub r9, r7, r1
    mov r0, r9
    mov r1, r8
    str r11, [sp, #0xc]
    bl FX_Atan2Idx
    mov r2, r0
    ldr r0, [sp]
    ldr r1, [sp, #8]
    add r3, sp, #0xc
    bl _ZN9CUtilGame22turnAngleWithSpeedCostEiiPl
    str r0, [sp, #8]
    ldr r0, [sp, #0xc]
    cmp r8, #0
    sub r0, r11, r0
    rsblt r8, r8, #0
    add r4, r4, r0
    cmp r9, #0
    smull r1, r0, r8, r8
    rsblt r9, r9, #0
    adds r8, r1, #0x800
    adc r3, r0, #0
    smull r2, r1, r9, r9
    adds r2, r2, #0x800
    mov r0, r8, lsr #0xc
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    orr r2, r2, r1, lsl #20
    orr r0, r0, r3, lsl #20
    mov r1, r2, asr #4
    add r0, r1, r0, asr #4
    bl FX_Sqrt
    ldr r2, [r10, #0x88]
    add r4, r4, r0, lsl #2
    ldrsh r2, [r2, #0x86]
    add r5, r5, #1
    mov r0, r6
    mov r1, r7
    cmp r5, r2
    ble ibau_L2
ibau_L3:
    mov r0, r4
    add sp, sp, #0x10
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::onShootEventTriggered(Unit *unit)
{
    (void)unit;
}
#else
asm void CUtilGame::onShootEventTriggered(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0x68
    add r7, sp, #8
    mov r5, r0
    mov r8, r1
    mov r4, r2
    mov r6, #6
oset_L0:
    ldmia r8!, {r0, r1, r2, r3}
    stmia r7!, {r0, r1, r2, r3}
    subs r6, r6, #1
    bne oset_L0
    cmp r4, #0
    mov r9, #0
    ble oset_L2
    add r8, sp, #8
    mov r7, r9
    mov r6, #1
oset_L1:
    ldr r0, [sp, #0x40]
    cmp r0, #0
    addle sp, sp, #0x68
    mvnle r0, #0
    ldmlefd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    ldr r0, [r5, #0x194]
    mov r1, r8
    bl _ZN12CBallPhysics13getStepLengthEv
    sub r4, r4, r0
    mov r0, r5
    mov r1, r8
    bl _ZN9CUtilGame21resetBallPhysicsStateEP9BallState
    mov r0, r5
    mov r1, r8
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _ZN9CUtilGame21stepBallFlightPhysicsEP9BallState
    str r7, [sp]
    str r6, [sp, #4]
    mov r0, r5
    mov r1, r8
    ldr r2, [sp, #8]
    ldr r3, [sp, #0xc]
    bl _ZN9CUtilGame22updateBallPhysicsFrameEP9BallStatellhh
    cmp r4, #0
    add r9, r9, #1
    bgt oset_L1
oset_L2:
    mov r0, r9
    add sp, sp, #0x68
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::triggerGoalCelebrationEvent(Unit *unit, int eventType)
{
    (void)unit; (void)eventType;
}
#else
asm void CUtilGame::triggerGoalCelebrationEvent(Unit *unit, int eventType)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r10, r0
    str r1, [sp, #0x10]
    mov r0, r1
    ldr r1, [sp, #0x68]
    str r2, [sp, #0x14]
    ldr r11, [sp, #0x60]
    ldr r9, [sp, #0x64]
    str r1, [sp, #0x68]
    mov r6, #0
    bl _ZN4Unit19getFieldActionParamEv
    ldr r1, [sp, #0x10]
    str r0, [sp, #0x30]
    ldr r2, [r1, #0x84]
    ldr r0, [r2]
    ldrh r1, [r2, #0x18]
    str r0, [sp, #0x20]
    ldr r0, [r2, #4]
    str r0, [sp, #0x1c]
    add r0, r1, #0x8000
    mov r0, r0, lsl #0x10
    mov r0, r0, lsr #0x10
    str r0, [sp, #0x18]
    ldr r0, [sp, #0x10]
    str r6, [r11]
    bl _Z18GetOpponentTeamIdxP4Unit
    str r0, [sp, #0x24]
    mov r0, #0x8000
    rsb r0, r0, #0
    mov r5, r6
    str r0, [sp, #0x34]
tgce_L0:
    ldr r1, [sp, #0x24]
    mov r0, r10
    mov r2, r5
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r4, r0
    beq tgce_L2
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    bne tgce_L2
    ldr r2, [r4, #0x84]
    ldr r0, [sp, #0x20]
    ldr r1, [r2]
    ldr r2, [r2, #4]
    subs r1, r1, r0
    rsbmi r7, r1, #0
    ldr r0, [sp, #0x1c]
    movpl r7, r1
    subs r0, r2, r0
    rsbmi r8, r0, #0
    movpl r8, r0
    cmp r7, #0x30000
    cmple r8, #0x30000
    bgt tgce_L2
    bl FX_Atan2Idx
    ldr r1, [sp, #0x18]
    mov r2, #0x6000
    str r0, [sp, #0x28]
    bl _Z18IsAngleWithinRangettt
    cmp r0, #0
    beq tgce_L2
    mov r1, r7
    mov r2, r8
    mov r0, r10
    bl _ZN9CUtilGame14calcApproxDistEll
    mov r7, r0
    cmp r7, #0x30000
    bgt tgce_L2
    mov r0, r4
    bl _ZN4Unit19getFieldActionParamEv
    ldr r1, [sp, #0x30]
    cmp r0, r1
    ldrgt r0, [sp, #0x68]
    mvngt r1, #0
    strgtb r1, [r0]
    bgt tgce_L3
    bne tgce_L1
    ldr r0, [sp, #0x68]
    mov r1, #0
    strb r1, [r0]
    mov r0, r1
    str r0, [sp]
    str r0, [sp, #4]
    ldr r0, [sp, #0x10]
    mov r2, #0
    str r0, [sp, #8]
    mov r0, r1
    str r0, [sp, #0xc]
    mov r0, r10
    mov r1, r4
    mov r3, #0x1e
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    ldr r1, [r11]
    cmp r0, r1
    strgt r0, [r11]
tgce_L1:
    mov r0, r4
    bl _ZN4Unit12getRawUnitIdEv
    ldr r1, [sp, #0x2c]
    mov r2, r6, lsl #1
    cmp r1, r7
    ldr r1, [sp, #0x14]
    add r6, r6, #1
    strh r0, [r1, r2]
    ble tgce_L2
    ldr r1, [sp, #0x18]
    ldr r0, [sp, #0x28]
    str r7, [sp, #0x2c]
    sub r1, r1, r0
    ldr r0, [sp, #0x34]
    str r1, [r9]
    cmp r1, r0
    addlt r0, r1, #0x10000
    strlt r0, [r9]
    blt tgce_L2
    cmp r1, #0x8000
    subgt r0, r1, #0x10000
    strgt r0, [r9]
tgce_L2:
    add r5, r5, #1
    cmp r5, #0xb
    blt tgce_L0
tgce_L3:
    mov r0, r6
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateGoalCelebrationStep(void)
{

}
#else
asm void CUtilGame::updateGoalCelebrationStep(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x38
    mov r10, r0
    mov r0, r1
    bl _Z7GetUniti
    mov r1, #1
    mov r7, r0
    strb r1, [sp, #0x14]
    ldr r0, [r7, #0x84]
    mov r4, #0
    ldrb r1, [r0, #0x1d]
    sub r0, r4, #0x80000001
    str r0, [sp, #0x10]
    cmp r1, #3
    cmpne r1, #2
    addeq sp, sp, #0x38
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, [r7, #0x88]
    ldrb r0, [r0, #0x30]
    cmp r0, #0
    addne sp, sp, #0x38
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r10
    mov r1, r7
    bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
    cmp r0, #0
    addne sp, sp, #0x38
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r5, sp, #0x20
    mov r1, r4
    mov r0, r5
    mov r2, #0x16
    bl MI_CpuFill8
    add r0, sp, #0x1c
    str r0, [sp]
    add r1, sp, #0x18
    str r1, [sp, #4]
    add r0, sp, #0x14
    str r0, [sp, #8]
    mov r0, r10
    mov r1, r7
    mov r2, r5
    str r4, [sp, #0xc]
    mov r3, #0xb
    bl _ZN9CUtilGame27triggerGoalCelebrationEventEP4Uniti
    str r4, [sp]
    str r4, [sp, #4]
    str r4, [sp, #8]
    mov r5, #0x1d
    mov r9, r0
    str r4, [sp, #0xc]
    mov r0, r10
    mov r1, r7
    mov r2, r4
    mov r3, r5
    bl _ZN9CUtilGame21applyShootChainEffectEP4UnitPK12SCommandInfoiiiS1_i
    mov r6, r0
    sub r0, r5, #0x1e
    ldrsb r1, [sp, #0x14]
    mov r5, #0
    cmp r1, r0
    moveq r6, r4
    cmp r9, #0
    addlt sp, sp, #0x38
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsb r0, [sp, #0x14]
    cmp r0, #0
    bne ugcs_L0
    mov r4, #7
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame17getMatchCalcParamEi
    ldr r8, [sp, #0x1c]
    sub r2, r9, #1
    add r1, r8, r6
    mul r1, r2, r1
    mul r3, r1, r0
    ldr r2, =0x51EB851F
    mov r0, r3, lsr #0x1f
    smull r1, r3, r2, r3
    add r3, r0, r3, asr #5
    rsb r6, r3, r6, lsl #1
    add r0, r3, r8, lsl #1
    str r0, [sp, #0x1c]
    cmp r6, #0
    ble ugcs_L0
    add r0, r6, r0
    bl _ZN6Random5RandBEm
    cmp r0, r6
    movlo r0, #1
    subhs r0, r4, #8
    strb r0, [sp, #0x14]
ugcs_L0:
    ldrsb r0, [sp, #0x14]
    cmp r0, #1
    bne ugcs_L7
    mov r8, #0
    mov r4, #1
    mov r11, #0x1e
    add r6, sp, #0x20
    b ugcs_L3
ugcs_L1:
    mov r0, r8, lsl #1
    ldrh r0, [r6, r0]
    mov r1, r5
    bl _Z18FindActiveUnitByNoti
    movs r1, r0
    beq ugcs_L2
    str r5, [sp]
    mov r0, r10
    mov r2, r11
    mov r3, r4
    str r4, [sp, #4]
    bl _ZN9CUtilGame18setUnitActionStateEP4Unitiiii
ugcs_L2:
    add r8, r8, #1
ugcs_L3:
    cmp r8, r9
    blt ugcs_L1
    ldr r0, [sp, #0x10]
    cmn r0, #0x80000001
    bge ugcs_L6
    ldr r0, [sp, #0x18]
    cmp r0, #0
    ldr r0, [r7, #0x84]
    ldrb r3, [r0, #0x1a]
    bge ugcs_L4
    ldr r0, =g3DFieldSprite
    str r5, [sp]
    mov r1, r7
    ldr r0, [r0]
    mov r2, #3
    b ugcs_L5
ugcs_L4:
    ldr r0, =g3DFieldSprite
    str r5, [sp]
    ldr r0, [r0]
    mov r1, r7
    mov r2, #2
ugcs_L5:
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
ugcs_L6:
    mov r0, r7
    mov r1, #5
    b ugcs_L8
ugcs_L7:
    mov r0, r7
    mov r1, #6
ugcs_L8:
    mov r2, #0x1e
    bl _ZN4Unit13setFieldStateEht
    mov r0, r10
    mov r2, r7
    mov r1, #0x19
    mov r3, #0
    bl _ZN9CUtilGame18consumeUnitStaminaEiP4UnitPKv
    ldr r1, [r7, #0x88]
    mov r0, #0x1e
    strb r0, [r1, #0x30]
    add sp, sp, #0x38
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::swapUnitPositions(SUnitFieldPresence *a, SUnitFieldPresence *b)
{
    if (a == NULL || b == NULL) {
        return;
    }
    fx32 ax = a->pos.x;
    fx32 ay = a->pos.y;
    a->pos.x = b->pos.x;
    a->pos.y = b->pos.y;
    b->pos.x = ax;
    b->pos.y = ay;
}

#ifdef NONMATCHING
BOOL CUtilGame::stopUnitMovement(Unit *unit)
{
    if (unit == NULL) {
        return FALSE;
    }
    unit->clearWaypoints();
    if (*(const s16 *)getUnitThinkActionData(unit) == 0x0A) {
        unit->thinkState->stridePhase = 1;
    }
    return TRUE;
}
#else
asm BOOL CUtilGame::stopUnitMovement(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, lr}
    movs r4, r1
    mov r5, r0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, pc}
    mov r0, r4
    bl _ZN4Unit14clearWaypointsEv
    mov r0, r5
    mov r1, r4
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    ldrsh r0, [r0]
    cmp r0, #0xa
    ldreq r0, [r4, #0x88]
    moveq r1, #1
    streqb r1, [r0, #0x2f]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

void CUtilGame::markReplayAborted(void)
{
    this->replayAbortFlag = 1;
}

int CUtilGame::getPossessionTeamIdx(void)
{
    return this->possessionTeamIdx;
}

void CUtilGame::setPkActiveTeam(int teamIdx)
{
    this->possessionTeamIdx = (u8)teamIdx;
}

s8 CUtilGame::getBallZoneIdx(void)
{
    return this->ballZoneIdx;
}

void CUtilGame::setPkPhase(int phase)
{
    if (phase == 0) {
        ((u8 *)&gLogicThink)[0x87F] = 0;
    }
    if (phase == 1 && isCutsceneActive()) {
        phase = 8;
    }
    this->ballZoneIdx = (s8)phase;
}

BOOL CUtilGame::isMatchStoppedOrEvent(void)
{
    return this->matchPlayState;
}

void CUtilGame::setMatchPlayState(u8 state)
{
    if (isMatchPlayStateLocked() != 1) {
        this->matchPlayState = state;
    }
}

BOOL CUtilGame::isMiniMatchActive(void)
{
    return this->matchEventMode;
}

void CUtilGame::setMatchEventMode(int mode)
{
    this->matchEventMode = (u8)mode;
}

fx32 *CUtilGame::getUnitOffensePosPtr(int idx)
{
    return this->unitBasePos[idx];
}

fx32 *CUtilGame::getUnitDefensePosPtr(int idx)
{
    return this->unitBasePos[idx];
}

FieldPos *CUtilGame::getUnitTeamBasePosPtr(Unit *unit)
{
    if (gGameData[0x1A] == 0) {
        return (FieldPos *)this->unitBasePos[unit->getTeamIdx()];
    }
    return (FieldPos *)this->unitBasePos[unit->getActiveWirelessAid()];
}

Unit *CUtilGame::getPkGoalkeeper(int teamIdx)
{
    for (int i = 0; i < 11; i++) {
        Unit *u = getThinkTeamUnit(teamIdx, i);
        if (u != NULL && isEffectiveGoalkeeper(u)) {
            return u;
        }
    }
    return NULL;
}

s16 CUtilGame::getMatchCalcParam(int idx)
{
    if ((u32)idx >= 0x20) {
        return 0;
    }
    return (*(s16 **)((u8 *)&gLogicThink + 0x7E4))[idx];
}

FieldPos *CUtilGame::getGoalkeeperFieldPos(int teamIdx)
{
    Unit *gk = getPkGoalkeeper(teamIdx);
    if (gk == NULL) {
        return NULL;
    }
    return (FieldPos *)getUnitFieldPosByIdx(gk->companionIdx, 0);
}

#ifdef NONMATCHING
BOOL CUtilGame::isAwayClearAllowed(void)
{
    return TRUE;
}
#else
asm BOOL CUtilGame::isAwayClearAllowed(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    ldreq r1, =gLogicThink
    ldreqb r0, [r1, #0x87f]
    cmpeq r0, #0
    movne r0, #1
    ldmnefd sp!, {r4, r5, r6, pc}
    ldr r0, =gBall
    ldrb r4, [r1, #0x882]
    ldr r0, [r0, #0x48]
    bl _Z7GetUniti
    mov r1, r0
    tst r4, #1
    mov r4, #1
    beq iaca_L1
    cmp r1, #0
    mov r5, #0
    beq iaca_L0
    mov r0, r6
    bl _ZN9CUtilGame21isEffectiveGoalkeeperEP4Unit
    cmp r0, #0
    movne r5, r4
iaca_L0:
    cmp r5, #0
    moveq r4, #0
iaca_L1:
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isUnitEligibleForClear(Unit *unit)
{
    (void)unit;
    return FALSE;
}
#else
asm BOOL CUtilGame::isUnitEligibleForClear(Unit *unit)
{
    stmfd sp!, {r3, lr}
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #0
    ldreq r0, =gLogicThink
    ldreqb r1, [r0, #0x87f]
    cmpeq r1, #0
    movne r0, #1
    ldmnefd sp!, {r3, pc}
    ldrb r0, [r0, #0x882]
    tst r0, #2
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isTeamInOwnHalf(int teamIdx)
{
    (void)teamIdx;
    return FALSE;
}
#else
asm BOOL CUtilGame::isTeamInOwnHalf(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    ldr r2, =gGameData
    mov r5, r0
    ldrb r0, [r2, #0x1a]
    mov r4, r1
    cmp r0, #0
    beq itio_L0
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, pc}
itio_L0:
    mov r7, #0
    add r6, r5, #0x270
    b itio_L2
itio_L1:
    mov r0, r5
    mov r1, r7
    bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
    cmp r0, #0
    ldrne r0, [r6, r7, lsl #2]
    subne r0, r0, r4
    strne r0, [r6, r7, lsl #2]
    add r7, r7, #1
itio_L2:
    cmp r7, #2
    blt itio_L1
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isUnitInOwnPenaltyBox(Unit *unit)
{
    (void)unit;
    return FALSE;
}
#else
asm BOOL CUtilGame::isUnitInOwnPenaltyBox(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    cmp r1, #0
    ldmnefd sp!, {r3, r4, r5, pc}
    mov r4, #0
    add r0, r5, #0xda
    mov r1, r4
    add r0, r0, #0x200
    mov r2, #2
    str r4, [r5, #0x26c]
    bl MI_CpuFill8
    mov r1, r4
    add r0, r5, #0x270
    mov r2, #8
    bl MI_CpuFill8
    mov r1, r4
    add r0, r5, #0x2dc
    mov r2, #4
    bl MI_CpuFill8
    mov r0, #1
    strb r0, [r5, #0x2e3]
    strb r0, [r5, #0x2e2]
    strb r0, [r5, #0x2e1]
    strb r0, [r5, #0x2e0]
    strb r4, [r5, #0x374]
    strb r4, [r5, #0x375]
    strb r4, [r5, #0x2d8]
    strb r4, [r5, #0x2d9]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

#ifdef NONMATCHING
const FieldRect *CUtilGame::getFieldAreaRect(int areaIdx)
{
    (void)areaIdx;
    return NULL;
}
#else
asm const FieldRect *CUtilGame::getFieldAreaRect(int areaIdx)
{
    cmp r1, #0xa
    addls pc, pc, r1, lsl #2
    b gfar_L8
gfar_L0:
    b gfar_L8
    b gfar_L8
    b gfar_L8
    b gfar_L1
    b gfar_L2
    b gfar_L4
    b gfar_L3
    b gfar_L4
    b gfar_L5
    b gfar_L6
    b gfar_L7
gfar_L1:
    add r0, r0, #0xc
    bx lr
gfar_L2:
    add r0, r0, #0x1c
    bx lr
gfar_L3:
    add r0, r0, #0x5c
    bx lr
gfar_L4:
    add r0, r0, #0x4c
    bx lr
gfar_L5:
    add r0, r0, #0x2c
    bx lr
gfar_L6:
    add r0, r0, #0x3c
    bx lr
gfar_L7:
    ldr r0, =gFieldBounds
    bx lr
gfar_L8:
    mov r0, #0
    bx lr
}
#endif

#ifdef NONMATCHING
fx32 *CUtilGame::getFieldAreaBounds(int areaType, int sideIdx)
{
    (void)areaType; (void)sideIdx;
    return NULL;
}
#else
asm fx32 *CUtilGame::getFieldAreaBounds(int areaType, int sideIdx)
{
    stmfd sp!, {r3, lr}
    cmp r1, #1
    beq gfab_L0
    cmp r1, #2
    beq gfab_L1
    b gfab_L2
gfab_L0:
    ldr r0, =gFieldAreaRects
    add r0, r0, r2, lsl #4
    ldmfd sp!, {r3, pc}
gfab_L1:
    ldr r0, =gGoalAreaAway
    add r0, r0, r2, lsl #4
    ldmfd sp!, {r3, pc}
gfab_L2:
    bl _ZN9CUtilGame16getFieldAreaRectEi
    ldmfd sp!, {r3, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateMatchFeverTimers(void)
{

}
#else
asm void CUtilGame::updateMatchFeverTimers(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r4, =gFieldEnvData
    movs r6, r2
    ldr r2, [r4, #0xdc]
    mov r7, r1
    str r2, [r7]
    ldr r1, [r4, #0xe0]
    add r2, r2, r6
    str r1, [r7, #4]
    ldr r1, [r4, #0xe4]
    mov r8, r0
    str r1, [r7, #8]
    ldr r12, [r4, #0xe8]
    sub r1, r1, r6
    mov r5, r3
    str r12, [r7, #0xc]
    str r2, [r7]
    str r1, [r7, #8]
    bmi umft_L0
    ldrb r1, [sp, #0x18]
    cmp r1, #0
    beq umft_L0
    mov r1, #1
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    bne umft_L1
umft_L0:
    ldr r0, [r7, #4]
    add r0, r0, r6
    str r0, [r7, #4]
umft_L1:
    cmp r6, #0
    blt umft_L2
    ldrb r0, [sp, #0x18]
    cmp r0, #0
    beq umft_L2
    mov r0, r8
    mov r1, #0
    bl _ZN9CUtilGame19isTeamKeeperEnabledEi
    cmp r0, #0
    bne umft_L3
umft_L2:
    ldr r0, [r7, #0xc]
    sub r0, r0, r6
    str r0, [r7, #0xc]
umft_L3:
    mov r0, r4
    mov r1, #1
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    ldrne r1, [r4, #0x150]
    ldrne r0, [r7, #4]
    addne r1, r1, r5
    cmpne r1, r0
    strgt r1, [r7, #4]
    mov r0, r4
    mov r1, #3
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    ldrne r1, [r4, #0x158]
    ldrne r0, [r7, #0xc]
    subne r1, r1, r5
    cmpne r1, r0
    strlt r1, [r7, #0xc]
    mov r0, r4
    mov r1, #0
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    ldrne r1, [r4, #0x14c]
    ldrne r0, [r7]
    addne r1, r1, r5
    cmpne r1, r0
    strgt r1, [r7]
    mov r0, r4
    mov r1, #2
    bl _ZN13SFieldEnvData12hasPitchWallEi
    cmp r0, #0
    ldrne r1, [r4, #0x154]
    ldrne r0, [r7, #8]
    subne r1, r1, r5
    cmpne r1, r0
    strlt r1, [r7, #8]
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::updateTeamFeverGauge(int teamIdx)
{
    (void)teamIdx;
}
#else
asm void CUtilGame::updateTeamFeverGauge(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, lr}
    sub sp, sp, #4
    mov r8, r0
    mov r6, #0
    mov r5, #0x6000
    mov r7, #1
    mov r2, r6
    mov r3, r5
    add r1, r8, #0xc
    str r7, [sp]
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    mov r0, r8
    mov r2, r5
    mov r3, r5
    add r1, r8, #0x1c
    str r7, [sp]
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    sub r4, r5, #0x1a000
    mov r0, r8
    str r7, [sp]
    add r1, r8, #0x5c
    mov r2, r4
    mov r3, r5
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    str r7, [sp]
    mov r0, r8
    add r1, r8, #0x4c
    mov r2, r7
    mov r3, r5
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    str r7, [sp]
    mov r3, r7
    mov r0, r8
    add r1, r8, #0x2c
    sub r2, r5, #0x24000
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    str r6, [sp]
    mov r2, r4
    mov r3, r5
    mov r0, r8
    add r1, r8, #0x3c
    bl _ZN9CUtilGame22updateMatchFeverTimersEv
    add sp, sp, #4
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::syncWirelessFeverState(void)
{

}
#else
asm void CUtilGame::syncWirelessFeverState(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r5, r0
    mov r6, r1
    mov r4, #0
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    movne r0, r4
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r5
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    movne r0, r4
    ldmnefd sp!, {r4, r5, r6, pc}
    add r0, r5, r6
    ldrb r0, [r0, #0x2da]
    cmp r0, #1
    movhs r0, r4
    ldmhsfd sp!, {r4, r5, r6, pc}
    ldr r0, [r5, #0x198]
    ldr r1, [r0]
    ldr r1, [r1, #0x14]
    blx r1
    cmp r0, #0
    moveq r0, r4
    ldmeqfd sp!, {r4, r5, r6, pc}
    mov r0, r5
    mov r1, r6
    bl _ZN9CUtilGame18onGoalScoreUpdatedEi
    cmp r0, #0
    moveq r0, r4
    ldmeqfd sp!, {r4, r5, r6, pc}
    mov r0, r5
    mov r1, r6
    bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
    cmp r0, #0
    movne r0, r4
    ldmnefd sp!, {r4, r5, r6, pc}
    bl _Z14GetUserTeamIdxv
    cmp r6, r0
    bne swfs_L1
    ldrb r0, [r5, #0x374]
    cmp r0, #0
    beq swfs_L0
    ldrb r0, [r5, #0x375]
    cmp r0, #0
    moveq r0, #1
    movne r0, r4
    ldmfd sp!, {r4, r5, r6, pc}
swfs_L0:
    mov r0, r4
    ldmfd sp!, {r4, r5, r6, pc}
swfs_L1:
    ldr r0, =gGameData
    ldrb r1, [r0, #0x8f]
    ldr r2, [r0]
    cmp r1, #1
    bne swfs_L2
    ldr r0, =0x00004650
    cmp r2, r0
    movlo r0, r4
    ldmlofd sp!, {r4, r5, r6, pc}
swfs_L2:
    cmp r1, #4
    bne swfs_L3
    ldr r0, =0x00008CA0
    cmp r2, r0
    movhi r0, #0
    ldmhifd sp!, {r4, r5, r6, pc}
swfs_L3:
    ldr r1, [r5, #0x26c]
    ldr r0, =0x51EB851F
    add r3, r1, #1
    umull r0, r1, r3, r0
    mov r1, r1, lsr #5
    mov r2, #0x64
    umull r0, r1, r2, r1
    subs r1, r3, r0
    str r3, [r5, #0x26c]
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    ldr r0, =gGameData
    ldrb r1, [r0, #0x98]
    ldrb r0, [r0, #0x99]
    sub r0, r1, r0
    mov r0, r0, lsl #2
    adds r4, r0, #2
    movmi r4, #0
    cmp r4, #0xc
    mov r0, #0x64
    movgt r4, #0xc
    bl _ZN6Random5RandBEm
    cmp r0, r4
    movlt r0, #1
    movge r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::resetAllFeverTimers(void)
{

}
#else
asm void CUtilGame::resetAllFeverTimers(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    mov r5, r1
    mov r4, r2
    bl _ZN9CUtilGame22isEncountCheckDisabledEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    mov r0, r6
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    add r0, r6, r4
    ldrb r1, [r0, #0x2dc]
    ldrb r0, [r0, #0x2e0]
    cmp r1, r0
    movhs r0, #0
    ldmhsfd sp!, {r4, r5, r6, pc}
    mov r0, r6
    mov r1, r5
    bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
    cmp r0, #0
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, pc}
    bl _Z14GetUserTeamIdxv
    cmp r5, r0
    bne raft_L1
    ldrb r0, [r6, #0x374]
    cmp r0, #0
    beq raft_L0
    ldrb r0, [r6, #0x375]
    cmp r0, #0
    moveq r0, #1
    movne r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
raft_L0:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
raft_L1:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isCutsceneActive(void)
{
    u8 mode = gGameData[0x8F];
    return (mode == 0x0D || mode == 0x0C);
}
#else
asm BOOL CUtilGame::isCutsceneActive(void)
{
    ldr r0, =gGameData
    mov r1, #1
    ldrb r0, [r0, #0x8f]
    cmp r0, #0xd
    cmpne r0, #0xc
    movne r1, #0
    mov r0, #1
    cmp r1, #0
    moveq r0, #0
    bx lr
}
#endif

BOOL CUtilGame::isTeamFeverTimerPositive(int teamIdx)
{
    return this->teamFeverTimer[teamIdx] > 0;
}

#ifdef NONMATCHING
int CUtilGame::getFeverGaugeLevel(int teamIdx)
{
    if (!isTeamFeverTimerPositive(teamIdx)) {
        return 0;
    }
    int level = (this->teamFeverTimer[teamIdx] + this->feverStageFrames - 1) / this->feverStageFrames;
    if (level < 0) {
        return 0;
    }
    if (level > 7) {
        return 7;
    }
    return level;
}
#else
asm int CUtilGame::getFeverGaugeLevel(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    mov r4, r1
    bl _ZN9CUtilGame24isTeamFeverTimerPositiveEi
    cmp r0, #0
    moveq r0, #0
    ldmeqfd sp!, {r3, r4, r5, pc}
    add r0, r5, r4, lsl #2
    ldr r0, [r0, #0x270]
    ldr r1, [r5, #8]
    add r0, r0, r1
    sub r0, r0, #1
    bl _s32_div_f
    cmp r0, #0
    movlt r0, #0
    ldmltfd sp!, {r3, r4, r5, pc}
    cmp r0, #7
    movgt r0, #7
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

int CUtilGame::getTeamFeverRemainingFrames(int teamIdx)
{
    if (!isTeamFeverTimerPositive(teamIdx)) {
        return 0;
    }
    int rem = this->teamFeverTimer[teamIdx];
    if (rem < 0) {
        rem = 0;
    }
    if (rem > this->feverMaxFrames) {
        rem = this->feverMaxFrames;
    }
    return rem;
}

void CUtilGame::setTeamFeverLevel(int teamIdx, int level)
{
    if (level > 0) {
        this->teamFeverTimer[teamIdx] = level * this->feverStageFrames;
    }
}

void CUtilGame::setTeamFeverFrames(int teamIdx, int frames)
{
    if (frames > 0) {
        this->teamFeverTimer[teamIdx] = frames;
    }
}

#ifdef NONMATCHING
BOOL CUtilGame::startTeamFever(int teamIdx)
{
    (void)teamIdx;
    return FALSE;
}
#else
asm BOOL CUtilGame::startTeamFever(int teamIdx)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r6, r0
    add r0, r6, #0xda
    mov r5, r1
    add r4, r0, #0x200
    ldrb r0, [r4, r5]
    cmp r0, #1
    movhs r0, #0
    ldmhsfd sp!, {r4, r5, r6, pc}
    bl _Z14GetUserTeamIdxv
    cmp r5, r0
    bne stf_L0
    ldrb r0, [r6, #0x374]
    cmp r0, #0
    movne r0, #1
    strneb r0, [r6, #0x375]
stf_L0:
    ldrb r2, [r4, r5]
    add r1, r6, r5, lsl #2
    mov r0, #1
    add r2, r2, #1
    strb r2, [r4, r5]
    ldr r2, [r6, #4]
    str r2, [r1, #0x270]
    ldmfd sp!, {r4, r5, r6, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::startWirelessTeamFever(int teamIdx, int aid)
{
    (void)teamIdx; (void)aid;
    return FALSE;
}
#else
asm BOOL CUtilGame::startWirelessTeamFever(int teamIdx, int aid)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    mov r9, r0
    add r0, r9, r2
    ldrb r2, [r0, #0x2dc]
    ldrb r0, [r0, #0x2e0]
    mov r8, r1
    cmp r2, r0
    movhs r0, #0
    ldmhsfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
    bl _Z14GetUserTeamIdxv
    cmp r8, r0
    bne swtf_L0
    ldrb r0, [r9, #0x374]
    cmp r0, #0
    movne r0, #1
    strneb r0, [r9, #0x375]
swtf_L0:
    ldr r0, =gWirelessUtil
    bl _ZN13CWirelessUtil21getConnectedAidBitmapEv
    mov r6, r0
    mov r7, #0
    add r4, r9, #0x2dc
    mov r5, #1
    b swtf_L3
swtf_L1:
    tst r6, r5, lsl r7
    beq swtf_L2
    mov r0, r7
    bl _Z19GetTeamByWirelessIdi
    cmp r8, r0
    ldreqb r0, [r4, r7]
    addeq r0, r0, #1
    streqb r0, [r4, r7]
swtf_L2:
    add r7, r7, #1
swtf_L3:
    cmp r7, #4
    blt swtf_L1
    ldr r1, [r9, #4]
    add r0, r9, r8, lsl #2
    str r1, [r0, #0x270]
    mov r0, #1
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::endTeamFever(int teamIdx)
{
    (void)teamIdx;
}
#else
asm void CUtilGame::endTeamFever(int teamIdx)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r4, r1
    mov r5, r0
    bl _Z14GetUserTeamIdxv
    cmp r4, r0
    bne etf_L0
    ldrb r0, [r5, #0x374]
    cmp r0, #0
    movne r0, #0
    strneb r0, [r5, #0x374]
    strneb r0, [r5, #0x375]
etf_L0:
    add r0, r5, r4, lsl #2
    mov r1, #0
    str r1, [r0, #0x270]
    add r0, r5, r4
    strb r1, [r0, #0x2d8]
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

void CUtilGame::setTeamFeverActive(int teamIdx, u8 active)
{
    this->teamFeverActive[teamIdx] = active;
}

BOOL CUtilGame::isTeamFeverActive(int teamIdx)
{
    return this->teamFeverActive[teamIdx];
}

void CUtilGame::setMatchFlag3B4(u8 val)
{
    this->matchFlag3B4 = val;
}

void CUtilGame::setMatchFlag3B6(u8 val)
{
    this->matchFlag3B6 = val;
}

void CUtilGame::setUnitAngleAndDir(Unit *unit, u16 angle)
{
    unit->fieldPresence->angle = angle;
    unit->fieldPresence->direction = AngleToDirection(angle);
}

#ifdef NONMATCHING
void CUtilGame::resetAllFieldUnitsToIdle(void)
{

}
#else
asm void CUtilGame::resetAllFieldUnitsToIdle(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, lr}
    sub sp, sp, #0xc
    mov r9, r0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    addne sp, sp, #0xc
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, pc}
    mov r8, #0
    mov r6, r8
    mvn r5, #0
    ldr r4, =g3DFieldSprite
    b rafu_L2
rafu_L0:
    mov r0, r8
    bl _Z7GetUniti
    movs r7, r0
    beq rafu_L1
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq rafu_L1
    str r6, [sp]
    str r6, [sp, #4]
    mov r0, r9
    mov r1, r7
    mov r2, r6
    mov r3, r5
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    ldr r0, [r7, #0x84]
    mov r1, r7
    ldrb r3, [r0, #0x1a]
    mov r2, r6
    str r6, [sp]
    ldr r0, [r4]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
rafu_L1:
    add r8, r8, #1
rafu_L2:
    cmp r8, #0x20
    blt rafu_L0
    mov r0, r9
    mov r1, #1
    mov r2, #0
    bl _ZN9CUtilGame16updateFieldUnitsEii
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, pc}
}
#endif

void CUtilGame::resetUnitAndReleaseBall(Unit *unit)
{
    if (unit == NULL || !unit->isOnField() || isEventPlaying()) {
        return;
    }
    setUnitThinkTarget(unit, 0, -1, 0, 0, 0);
    releaseBallFromUnit(unit, TRUE);
}

BOOL CUtilGame::isAlwaysFalseStub(void)
{
    return FALSE;
}

BOOL CUtilGame::isIdleThinkAction(int action)
{
    return action == 0 || action == 2 || action == 0x2D;
}

BOOL CUtilGame::isZoneThrowInOrCorner(int zoneIdx)
{
    return zoneIdx == 2 || zoneIdx == 3;
}

BOOL CUtilGame::isZoneFreeKickOrGoalKick(int zoneIdx)
{
    return zoneIdx == 4 || zoneIdx == 8;
}

BOOL CUtilGame::isBallZonePkShoot(int zoneIdx)
{
    return zoneIdx == 1 || zoneIdx == 8;
}

void CUtilGame::resetSetPieceTimerState(void)
{
    this->setPieceSlotA = -1;
    this->setPieceSlotB = -1;
    this->setPieceStateB = 0;
    this->setPieceStateC = 0;
    this->setPieceStateA = 0;
}

int CUtilGame::getSetPieceStateA(void)
{
    return this->setPieceStateA;
}

void CUtilGame::setSetPieceStateA(int state)
{
    if ((u32)state >= 5) {
        state = 0;
    }
    this->setPieceStateA = state;
}

int CUtilGame::getSetPieceStateB(void)
{
    return this->setPieceStateB;
}

int CUtilGame::getSetPieceStateC(void)
{
    return this->setPieceStateC;
}

void CUtilGame::setSetPieceStateB(int state)
{
    if ((u32)state >= 4) {
        state = 0;
    }
    this->setPieceStateB = state;
}

void CUtilGame::setSetPieceStateC(int state)
{
    if ((u32)state >= 4) {
        state = 0;
    }
    this->setPieceStateC = state;
}

void CUtilGame::setShootMissSubState(int subState)
{
    this->shootMissSubState = subState;
}

void CUtilGame::setShootMissReason(int reason)
{
    this->shootMissReason = reason;
}
