// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern int GetTeamCurrentGoalScore(int teamIdx);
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
void _Z18FindActiveUnitByNoii(void);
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
void _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i(void);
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
    int head = this->goalHistoryHead[teamIdx];
    if (head < 0) {
        return 0;
    }
    int idx = this->eventRecordTail[teamIdx];
    int count = (head + 32 - idx + 1) % 32;
    if (count == 0) {
        count = 32;
    }
    int result = 0;
    for (int i = 0; i < count; i++) {
        if (idx >= 32) {
            idx = 0;
        }
        MatchEventSyncRecord *rec = (MatchEventSyncRecord *)this->getEventRecordAt(teamIdx, idx);
        idx++;
        if (rec != NULL && rec->eventType != 13 && rec->eventType != 12) {
            result++;
        }
    }
    return result;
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

BOOL CUtilGame::setEventRecordHead(int teamIdx, int headIdx)
{
    if ((u32)headIdx >= 64) {
        return FALSE;
    }
    this->eventRecordHead[teamIdx] = headIdx;
    if (headIdx == 0 && this->eventRecordTail[teamIdx] == -1) {
        this->eventRecordTail[teamIdx] = 0;
    } else if (headIdx == this->eventRecordTail[teamIdx]) {
        this->eventRecordTail[teamIdx] = (headIdx + 1) % 32;
    }
    return TRUE;
}

void *CUtilGame::allocNextEventRecord(int teamIdx)
{
    this->setEventRecordHead(teamIdx, (this->eventRecordHead[teamIdx] + 1) % 32);
    return this->getEventRecordAt(teamIdx, this->eventRecordHead[teamIdx]);
}

MatchEventSyncRecord *CUtilGame::getActiveEventRecord(void)
{
    MatchEventSyncRecord *a = (MatchEventSyncRecord *)this->getLatestEventRecord(0);
    MatchEventSyncRecord *b = (MatchEventSyncRecord *)this->getLatestEventRecord(1);
    if (a == NULL && b == NULL) {
        return NULL;
    }
    if (a != NULL && b == NULL) {
        return a;
    }
    if (a == NULL && b != NULL) {
        return b;
    }
    if (a->eventPhase > b->eventPhase) {
        return a;
    }
    if (a->eventPhase < b->eventPhase) {
        return b;
    }
    if (a->eventFlags > b->eventFlags) {
        return a;
    }
    return b;
}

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

void CUtilGame::updatePkTurnState(void)
{
    this->teamScores[0] = (u8)GetTeamCurrentGoalScore(0);
    this->teamScores[1] = (u8)GetTeamCurrentGoalScore(1);
    MI_CpuCopy8(&this->pkState, &this->prevPkState, sizeof(SPkState));
    this->teamPkScores[0] = (u8)this->pkState.score[0];
    this->teamPkScores[1] = (u8)this->pkState.score[1];
    this->goalHistoryHead[0] = this->eventRecordHead[0];
    this->goalHistoryHead[1] = this->eventRecordHead[1];
}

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
    if (this->isMatchStoppedOrEvent() == 13) {
        this->setMatchPlayState((u8)this->prevPlayState);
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
    bl _Z18FindActiveUnitByNoii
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

BOOL CUtilGame::stopUnitMovement(Unit *unit)
{
    if (unit == NULL) {
        return FALSE;
    }
    unit->clearWaypoints();
    if (*(s16 *)this->getUnitThinkActionData(unit) == 10) {
        *((u8 *)unit->thinkState + 0x2F) = 1;
    }
    return TRUE;
}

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
    if (this->getBallZoneIdx() != 0 || *((u8 *)&gLogicThink + 0x87F) != 0) {
        return TRUE;
    }
    u8 flags = *((u8 *)&gLogicThink + 0x882);
    Unit *holder = GetUnit(gBall.ownerUnitIdx);
    BOOL allowed = TRUE;
    if (flags & 1) {
        BOOL isGk = FALSE;
        if (holder != NULL && this->isEffectiveGoalkeeper(holder)) {
            isGk = TRUE;
        }
        if (!isGk) {
            allowed = FALSE;
        }
    }
    return allowed;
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

BOOL CUtilGame::isUnitEligibleForClear(Unit *unit)
{
    if (this->getBallZoneIdx() != 0 || *((u8 *)&gLogicThink + 0x87F) != 0) {
        return TRUE;
    }
    return (*((u8 *)&gLogicThink + 0x882) & 2) == 0;
}

#pragma optimization_level 2
void CUtilGame::isTeamInOwnHalf(int delta)
{
    if (gGameData[0x1A] != 0) {
        if (gWirelessUtil[0x64] == 0) {
            return;
        }
    }
    for (int i = 0; i < 2; i++) {
        if (this->isTeamFeverTimerPositive(i)) {
            this->teamFeverTimer[i] -= delta;
        }
    }
}
#pragma optimization_level reset

void CUtilGame::isUnitInOwnPenaltyBox(Unit *unit)
{
    if (unit != NULL) {
        return;
    }
    *((int *)((u8 *)this + 0x26C)) = 0;
    MI_CpuFill8(this->teamFeverUsedCount, 0, 2);
    MI_CpuFill8(this->teamFeverTimer, 0, 8);
    MI_CpuFill8(this->wirelessFeverUsed, 0, 4);
    this->wirelessFeverLimit[3] = 1;
    this->wirelessFeverLimit[2] = 1;
    this->wirelessFeverLimit[1] = 1;
    this->wirelessFeverLimit[0] = 1;
    this->matchFlag374 = 0;
    this->matchFlag375 = 0;
    this->teamFeverActive[0] = 0;
    this->teamFeverActive[1] = 0;
}

const FieldRect *CUtilGame::getFieldAreaRect(int areaIdx)
{
    switch (areaIdx) {
    case 3:
        return (const FieldRect *)((u8 *)this + 0x0C);
    case 4:
        return (const FieldRect *)((u8 *)this + 0x1C);
    case 6:
        return (const FieldRect *)((u8 *)this + 0x5C);
    case 5:
    case 7:
        return (const FieldRect *)((u8 *)this + 0x4C);
    case 8:
        return (const FieldRect *)((u8 *)this + 0x2C);
    case 9:
        return (const FieldRect *)((u8 *)this + 0x3C);
    case 10:
        return (const FieldRect *)&gFieldBounds;
    default:
        return NULL;
    }
}

#pragma optimization_level 2
fx32 *CUtilGame::getFieldAreaBounds(int areaType, int sideIdx)
{
    switch (areaType) {
    case 1:
        return (fx32 *)((u8 *)gFieldAreaRects + sideIdx * 0x10);
    case 2:
        return (fx32 *)((u8 *)&gGoalAreaAway + sideIdx * 0x10);
    default:
        return (fx32 *)this->getFieldAreaRect(areaType);
    }
}
#pragma optimization_level reset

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

BOOL CUtilGame::isCutsceneActive(void)
{
    BOOL isCutscene = (gGameData[0x8F] == 13 || gGameData[0x8F] == 12);
    return isCutscene ? TRUE : FALSE;
}

BOOL CUtilGame::isTeamFeverTimerPositive(int teamIdx)
{
    return this->teamFeverTimer[teamIdx] > 0;
}

#pragma opt_propagation off
int CUtilGame::getFeverGaugeLevel(int teamIdx)
{
    if (!this->isTeamFeverTimerPositive(teamIdx)) {
        return 0;
    }
    int rem = this->teamFeverTimer[teamIdx];
    int stage = this->feverStageFrames;
    int level = (rem + stage - 1) / stage;
    if (level < 0) {
        return 0;
    }
    if (level > 7) {
        level = 7;
    }
    return level;
}
#pragma opt_propagation reset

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

BOOL CUtilGame::startTeamFever(int teamIdx)
{
    if (this->teamFeverUsedCount[teamIdx] >= 1) {
        return FALSE;
    }
    if (teamIdx == GetUserTeamIdx()) {
        if (this->matchFlag374 != 0) {
            this->matchFlag375 = 1;
        }
    }
    this->teamFeverUsedCount[teamIdx]++;
    this->teamFeverTimer[teamIdx] = this->feverMaxFrames;
    return TRUE;
}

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

void CUtilGame::endTeamFever(int teamIdx)
{
    if (teamIdx == GetUserTeamIdx()) {
        if (this->matchFlag374 != 0) {
            this->matchFlag374 = 0;
            this->matchFlag375 = 0;
        }
    }
    this->teamFeverTimer[teamIdx] = 0;
    this->teamFeverActive[teamIdx] = 0;
}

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
#pragma optimization_level 2
void CUtilGame::resetAllFieldUnitsToIdle(void)
{
    if (this->isEventPlaying()) {
        return;
    }
    for (int i = 0; i < 32; i++) {
        Unit *u = GetUnit(i);
        if (u != NULL && u->isOnField()) {
            this->setUnitThinkTarget(u, 0, -1, NULL, NULL, 0);
            g3DFieldSprite->setUnitMotion(u, 0, u->fieldPresence->direction, FALSE);
        }
    }
    this->updateFieldUnits(1, 0);
}
#pragma optimization_level reset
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
    bl _ZN9CUtilGame18setUnitThinkTargetEP4UnitiiPK8FieldPosS4_i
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
    setUnitThinkTarget(unit, 0, -1, NULL, NULL, 0);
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
