// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CAllocator.hpp"
#include "CConfig.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

extern u8 gWirelessUtil[];
extern u8 gGameData[];
extern u8 gPlayScreenCtx[];
extern u8 gBallTargetPos[];
extern u8 gBallLaunchPos[];

extern "C" {
void _ZN14C3DFieldSprite17setUnitVisibilityEii(void);
void _ZN9CUtilGame14calcApproxDistEll(void);
void _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos(void);
void _ZN9CUtilGame22getUnitThinkActionDataEP4Unit(void);
void _s32_div_f(void);
void _Z14GetUnitTeamIdxP4Unit(void);
void _Z16GetUnitPitchSideP4Unit(void);
void _Z16IsUnitBallHolderP4Unit(void);
void _Z16UnitHasWaypointsPK4Unit(void);
void _Z17IsFieldPosInvalidPKv(void);
void _Z18GetOpponentTeamIdxP4Unit(void);
void _Z18InvalidateFieldPosPv(void);
void _Z19IsWirelessMatchModev(void);
void _Z20IsPointInsideGoalBoxll(void);
void _Z21GetUnitPitchSideByIdxi(void);
void _Z7GetUniti(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN11CLogicThink17getTeamMatchStatsEi(void);
void _ZN11ShootRecord14setKeeperPowerEi(void);
void _ZN11ShootRecord15setShooterPowerEi(void);
void _ZN11ShootRecord16isFirstShootStepEv(void);
void _ZN11ShootRecord17isSpecialShoot502Ev(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb(void);
void _ZN14C3DFieldSprite15playShootEffectEP4Uniti(void);
void _ZN4Unit10getTeamIdxEv(void);
void _ZN4Unit12setDirectionEhi(void);
void _ZN4Unit13addFieldFlagsEt(void);
void _ZN4Unit14addStatusFlagsEt(void);
void _ZN4Unit14getThinkActionEv(void);
void _ZN4Unit16removeFieldFlagsEt(void);
void _ZN4Unit9isOnFieldEv(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii(void);
void _ZN9CUtilGame14resetMatchSlotEv(void);
void _ZN9CUtilGame15calcPkTargetPosEP4UnitP8FieldPosii(void);
void _ZN9CUtilGame15getPkGoalkeeperEi(void);
void _ZN9CUtilGame16allocShootRecordEv(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _ZN9CUtilGame16getThinkTeamUnitEii(void);
void _ZN9CUtilGame16isCutsceneActiveEv(void);
void _ZN9CUtilGame16isUnitStaminaLowEP4Unit(void);
void _ZN9CUtilGame16onShootGoalEventEP4Unit(void);
void _ZN9CUtilGame16onShootMissEventEP4Unit(void);
void _ZN9CUtilGame16updateFieldUnitsEii(void);
void _ZN9CUtilGame17calcFieldDistanceEPvS0_(void);
void _ZN9CUtilGame17isTeamFeverActiveEi(void);
void _ZN9CUtilGame17resetMatchRecordsEv(void);
void _ZN9CUtilGame17setMatchEventModeEi(void);
void _ZN9CUtilGame17setMatchPlayStateEh(void);
void _ZN9CUtilGame18calcBallLandingPosEP9BallStateP8FieldPos(void);
void _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii(void);
void _ZN9CUtilGame18triggerShootBattleEP4UnitS1_(void);
void _ZN9CUtilGame19calcApproxCoordDistEllll(void);
void _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti(void);
void _ZN9CUtilGame19setCommandPauseFlagEii(void);
void _ZN9CUtilGame20getUnitDefensePosPtrEi(void);
void _ZN9CUtilGame20resetUnitThinkActionEP4Uniti(void);
void _ZN9CUtilGame21getCurrentShootRecordEv(void);
void _ZN9CUtilGame21onShootEventTriggeredEP4Unit(void);
void _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo(void);
void _ZN9CUtilGame22getTeamShootChainStateEi(void);
void _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit(void);
void _ZN9CUtilGame23resetSetPieceTimerStateEv(void);
void _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit(void);
void _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i(void);
void _ZN9CUtilGame24isBallClearOrThrowGroundEi(void);
void _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi(void);
void _ZN9CUtilGame24setBallHolderForSetPieceEP4Unitii(void);
void _ZN9CUtilGame25getCurrentAntiShootRecordEv(void);
void _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei(void);
void _ZN9CUtilGame28resetBallAndUnitsForSetPieceEP4Unitii(void);
}

CUtilGame::CUtilGame()
{
    this->feverMaxFrames = gConfig.getParam("HEATUP_REMAIN_MAX") * 30;
    this->feverStageFrames = this->feverMaxFrames / 7;
    this->matchEventBuf = NULL;
    this->ballPhysics = NULL;
    this->thinkManager = NULL;
    this->matchFlag374 = 0;
    this->matchFlag375 = 0;
    this->matchTimer398 = 0;
    this->matchEventBuf = gAllocator.allocate(0x400);
    this->recordBuf1F4 = gAllocator.allocate(0x384);
    this->recordBuf1F8 = gAllocator.allocate(0xF78);
    this->recordBuf1FC = gAllocator.allocate(0xF780);
    this->shootRecords = (ShootRecord *)gAllocator.allocate(0x180);
    this->encountRecords = (EncountRecord *)gAllocator.allocate(0x180);
    this->antiShootRecords = (AntiShootRecord *)gAllocator.allocate(0x300);
    this->cmdEventStates = (u8 *)gAllocator.allocate(0x04);
    this->recordBuf20C = gAllocator.allocate(0x20);
    resetMatchActionTimer();
    gMatchCollisionHelper = new CMatchCollisionHelper();
}

CUtilGame::~CUtilGame()
{
    release();
}

void CUtilGame::release(void)
{
    gAllocator.deallocate(this->matchEventBuf);
    gAllocator.deallocate(this->recordBuf1F4);
    gAllocator.deallocate(this->recordBuf1F8);
    gAllocator.deallocate(this->recordBuf1FC);
    gAllocator.deallocate(this->shootRecords);
    gAllocator.deallocate(this->encountRecords);
    gAllocator.deallocate(this->antiShootRecords);
    gAllocator.deallocate(this->cmdEventStates);
    gAllocator.deallocate(this->recordBuf20C);
    if (gMatchCollisionHelper != NULL) {
        delete gMatchCollisionHelper;
        gMatchCollisionHelper = NULL;
    }
}

BOOL CUtilGame::hasThinkManager(void)
{
    return this->thinkManager != NULL;
}

#ifdef NONMATCHING
int CUtilGame::getUnitKickAccuracy(Unit *unit)
{
    (void)unit;
    return 0;
}
#else
asm int CUtilGame::getUnitKickAccuracy(Unit *unit)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x20
    mov r10, r0
    mov r9, r1
    mov r8, r2
    mov r11, r3
    mov r4, #2
    mov r6, #1
    mov r7, #0
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #1
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r8, #0x5c]
    cmp r0, #0
    beq guka_L0
    cmp r0, #1
    beq guka_L8
    cmp r0, #2
    beq guka_L11
    b guka_L12
guka_L0:
    mov r0, r10
    mov r1, r6
    mov r2, r7
    bl _ZN9CUtilGame16updateFieldUnitsEii
    mov r0, r10
    bl _ZN9CUtilGame16allocShootRecordEv
    mov r5, r0
    mov r0, r9
    strb r7, [r5, #0xe]
    bl _Z18GetOpponentTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame15getPkGoalkeeperEi
    ldrsh r2, [r9, #0x94]
    mov r4, r0
    mov r0, r10
    strb r2, [r5, #0xc]
    str r7, [sp]
    str r6, [sp, #4]
    str r4, [sp, #8]
    mov r1, r9
    mov r2, r7
    mov r3, #4
    str r7, [sp, #0xc]
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r5
    bl _ZN11ShootRecord15setShooterPowerEi
    cmp r4, #0
    beq guka_L1
    ldrsh r2, [r4, #0x94]
    mov r0, r10
    mov r1, r4
    strb r2, [r5, #0xd]
    str r7, [sp]
    stmib sp, {r6, r9}
    mov r2, r7
    mov r3, #8
    str r7, [sp, #0xc]
    bl _ZN9CUtilGame24calcUnitCommandBasePowerEP4UnitPK12SCommandInfoiiiS1_i
    mov r1, r0
    mov r0, r5
    bl _ZN11ShootRecord14setKeeperPowerEi
    mov r0, #0x1e
    strh r0, [r5, #0xa]
guka_L1:
    mov r0, r9
    mov r4, #1
    mov r6, #0
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame17isTeamFeverActiveEi
    cmp r0, #0
    ldrneb r0, [r5, #0xf]
    mov r1, r9
    mov r2, #0
    orrne r0, r0, #8
    strneb r0, [r5, #0xf]
    mov r0, r10
    bl _ZN9CUtilGame22applyShootCommandBonusEP4UnitPK12SCommandInfo
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #1
    ldreqb r0, [r5, #0xf]
    orreq r0, r0, #0x10
    streqb r0, [r5, #0xf]
    beq guka_L2
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    mov r1, r0
    mov r0, r10
    bl _ZN9CUtilGame22getTeamShootChainStateEi
    cmp r0, #2
    ldreqb r0, [r5, #0xf]
    orreq r0, r0, #0x20
    streqb r0, [r5, #0xf]
guka_L2:
    cmp r11, #0
    mov r7, #2
    beq guka_L5
    mov r4, #1
    strb r4, [r8, #0x5c]
    mov r0, r5
    strb r6, [r10, #0x36d]
    bl _Z18InvalidateFieldPosPv
    ldrb r0, [r8, #0x5b]
    mov r1, #6
    tst r0, #0x80
    moveq r4, r6
    cmp r4, #0
    ldrneb r0, [r5, #0xf]
    orrne r0, r0, #1
    strneb r0, [r5, #0xf]
    ldrb r2, [r5, #0xf]
    mov r0, r10
    orr r2, r2, #0x40
    strb r2, [r5, #0xf]
    bl _ZN9CUtilGame17setMatchPlayStateEh
    ldrb r1, [r8, #0x5e]
    mov r0, r10
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    mov r0, r10
    bne guka_L3
    mov r1, #1
    b guka_L4
guka_L3:
    mov r1, #0xd
guka_L4:
    bl _ZN9CUtilGame17setMatchEventModeEi
    mov r1, #1
    mov r0, r10
    mov r2, r1
    bl _ZN9CUtilGame19setCommandPauseFlagEii
    mov r0, r10
    bl _ZN9CUtilGame14resetMatchSlotEv
    mov r0, r10
    bl _ZN9CUtilGame14resetMatchSlotEv
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
guka_L5:
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r5, r0
    mov r0, r10
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    ldrb r1, [r0, #0x29]
    mov r1, r1, lsl #0x18
    mov r1, r1, lsr #0x1c
    cmp r1, #2
    cmpne r1, #5
    ldreqsh r0, [r0, #0x22]
    streqh r0, [r5, #8]
    mov r0, r5
    bl _ZN11ShootRecord17isSpecialShoot502Ev
    cmp r0, #0
    bne guka_L7
    ldr r1, [r8, #0x18]
    mov r0, r10
    str r1, [sp]
    ldr r2, [r8, #0x1c]
    mov r1, r9
    str r2, [sp, #4]
    ldr r3, [r9, #0x84]
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame16onShootGoalEventEP4Unit
    cmp r0, #1
    bne guka_L6
    ldr r5, =gPlayScreenCtx
    ldr r6, =0x0000191F
    str r4, [sp]
    mov r11, #0x14
    ldr r0, [r5]
    mov r2, r6
    mov r3, r11
    mov r1, #0
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r4, [sp]
    ldr r0, [r5]
    mov r1, r4
    mov r2, r6
    mov r3, r11
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r4, [r0, #0x3a5]
    b guka_L7
guka_L6:
    ldr r5, =gPlayScreenCtx
    ldr r11, =0x00005044
    str r4, [sp]
    ldr r0, [r5]
    mov r1, r6
    mov r2, r11
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r4, [sp]
    ldr r0, [r5]
    mov r1, r4
    mov r2, r11
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r6, [r0, #0x3a5]
guka_L7:
    mov r0, r10
    bl _ZN9CUtilGame17resetMatchRecordsEv
    strb r7, [r8, #0x5c]
    b guka_L12
guka_L8:
    mov r0, r10
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r5, r0
    mov r0, r10
    bl _ZN9CUtilGame25getCurrentAntiShootRecordEv
    ldrb r1, [r0, #0x29]
    mov r1, r1, lsl #0x18
    mov r1, r1, lsr #0x1c
    cmp r1, #2
    cmpne r1, #5
    ldreqsh r0, [r0, #0x22]
    streqh r0, [r5, #8]
    mov r0, r5
    bl _ZN11ShootRecord17isSpecialShoot502Ev
    cmp r0, #0
    bne guka_L10
    ldr r1, [r8, #0x18]
    mov r0, r10
    str r1, [sp]
    ldr r2, [r8, #0x1c]
    mov r1, r9
    str r2, [sp, #4]
    ldr r3, [r9, #0x84]
    ldmia r3, {r2, r3}
    bl _ZN9CUtilGame16onShootGoalEventEP4Unit
    cmp r0, #1
    bne guka_L9
    ldr r5, =gPlayScreenCtx
    ldr r7, =0x0000191F
    str r6, [sp]
    mov r11, #0x14
    ldr r0, [r5]
    mov r2, r7
    mov r3, r11
    mov r1, #0
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r6, [sp]
    ldr r0, [r5]
    mov r1, r6
    mov r2, r7
    mov r3, r11
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r6, [r0, #0x3a5]
    b guka_L10
guka_L9:
    ldr r5, =gPlayScreenCtx
    ldr r11, =0x00005044
    str r6, [sp]
    ldr r0, [r5]
    mov r1, r7
    mov r2, r11
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    str r6, [sp]
    ldr r0, [r5]
    mov r1, r6
    mov r2, r11
    mov r3, #0x14
    bl _ZN14C3DFieldSprite15playShootEffectEP4Uniti
    ldr r0, [r5]
    strb r7, [r0, #0x3a5]
guka_L10:
    strb r4, [r8, #0x5c]
    b guka_L12
guka_L11:
    add sp, sp, #0x20
    strb r7, [r8, #0x5c]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
guka_L12:
    mov r0, r10
    mov r7, #1
    mov r6, #0
    bl _ZN9CUtilGame21getCurrentShootRecordEv
    mov r5, r0
    ldrsb r0, [r5, #0xd]
    bl _Z7GetUniti
    movs r4, r0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsb r0, [r5, #0xc]
    bl _Z7GetUniti
    str r0, [sp, #0x14]
    ldrb r1, [r8, #0x5e]
    mov r0, r10
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    beq guka_L17
    mov r0, r5
    bl _ZN11ShootRecord16isFirstShootStepEv
    cmp r0, #0
    ldrneb r6, [r5, #0x13]
    ldrsb r0, [r5, #0xd]
    ldreqb r6, [r5, #0x12]
    bl _Z21GetUnitPitchSideByIdxi
    add r7, sp, #0x18
    mov r3, r0
    mov r0, r10
    mov r1, r4
    mov r2, r7
    str r6, [sp]
    bl _ZN9CUtilGame15calcPkTargetPosEP4UnitP8FieldPosii
    cmp r6, #2
    bne guka_L14
    mov r3, #0
    str r3, [sp]
    mov r2, #0x1e
    mov r0, r10
    mov r1, r4
    str r3, [sp, #4]
    mov r4, #0xa
    sub r3, r2, #0x1f
    str r4, [sp, #8]
guka_L13:
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    b guka_L32
guka_L14:
    mov r2, #0x20
    str r7, [sp]
    mov r7, #0
    str r7, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x21
    str r7, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    bne guka_L15
    mov r1, #1
    cmp r6, #3
    mov r0, #3
    ldreq r1, [r4, #0x84]
    moveq r0, #7
    mov r2, #2
    streqb r0, [r1, #0x1a]
    streqb r2, [r5, #0xe]
    ldrne r2, [r4, #0x84]
    strneb r1, [r2, #0x1a]
    b guka_L16
guka_L15:
    mov r0, #2
    cmp r6, #1
    ldr r1, [r4, #0x84]
    moveq r0, #5
    mov r2, #3
    streqb r0, [r1, #0x1a]
    streqb r2, [r5, #0xe]
    strneb r2, [r1, #0x1a]
guka_L16:
    strneb r0, [r5, #0xe]
    b guka_L31
guka_L17:
    ldrb r1, [r8, #0x58]
    mov r0, r10
    bl _ZN9CUtilGame24isBallClearOrThrowGroundEi
    cmp r0, #0
    beq guka_L18
    strb r7, [r5, #0xe]
    str r6, [sp]
    mov r2, #0x1f
    str r6, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x20
    str r6, [sp, #8]
    b guka_L13
guka_L18:
    mov r0, r4
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne guka_L32
    ldr r2, =gBall
    add r3, sp, #0x18
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame19onSetPieceSetupDoneEP4Uniti
    cmp r0, #0
    beq guka_L32
    ldr r1, [r4, #0x84]
    ldr r0, [sp, #0x18]
    ldr r1, [r1]
    subs r11, r1, r0
    ldr r1, [r4, #0x84]
    ldr r0, [sp, #0x1c]
    ldr r1, [r1, #4]
    rsbmi r11, r11, #0
    subs r7, r1, r0
    ldrsh r1, [r5, #0xa]
    ldr r0, =gLogicThink
    rsbmi r7, r7, #0
    bl _ZN11CLogicThink14getCommandInfoEi
    ldrb r1, [r5, #0xf]
    mov r6, r0
    tst r1, #0x30
    beq guka_L21
    ldr r0, [sp, #0x14]
    ldr r1, [r0, #0x84]
    ldr r1, [r1, #4]
    str r1, [sp, #0x10]
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    ldr r2, [sp, #0x10]
    mov r0, r10
    bl _ZN9CUtilGame16onShootMissEventEP4Unit
    cmp r0, #0
    bne guka_L21
    mov r6, #0
    str r6, [sp]
    mov r2, #0x31
    str r6, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x32
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    mov r0, r4
    bne guka_L19
    mov r1, r6
    mov r2, r6
    b guka_L20
guka_L19:
    mov r2, r6
    mov r1, #4
guka_L20:
    bl _ZN4Unit12setDirectionEhi
    b guka_L30
guka_L21:
    cmp r6, #0
    beq guka_L24
    ldrb r0, [r6]
    mov r1, #1
    mov r3, r1
    cmp r0, #5
    cmpne r0, #6
    movne r3, #0
    mov r2, r1
    cmp r3, #0
    bne guka_L22
    ldrb r0, [r6]
    cmp r0, #7
    movne r2, #0
guka_L22:
    cmp r2, #0
    bne guka_L23
    ldrb r0, [r6]
    cmp r0, #8
    movne r1, #0
guka_L23:
    cmp r1, #0
    bne guka_L27
guka_L24:
    ldr r1, [r4, #0x84]
    add r2, sp, #0x18
    mov r0, r10
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, #0x10000
    ble guka_L27
    cmp r11, r7, lsl #1
    mov r6, #1
    mov r7, #0
    ble guka_L27
    str r7, [sp]
    mov r2, #0x1d
    str r7, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x1e
    str r7, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    bne guka_L25
    ldr r2, [r4, #0x84]
    ldr r0, [sp, #0x18]
    ldr r1, [r2]
    cmp r1, r0
    mov r0, #3
    movgt r0, #7
    strgtb r0, [r2, #0x1a]
    movgt r0, #2
    strgtb r0, [r5, #0xe]
    strleb r6, [r2, #0x1a]
    b guka_L26
guka_L25:
    ldr r3, [r4, #0x84]
    ldr r1, [sp, #0x18]
    ldr r2, [r3]
    mov r0, #2
    cmp r2, r1
    movgt r0, #5
    mov r1, #3
    strgtb r0, [r3, #0x1a]
    strgtb r1, [r5, #0xe]
    strleb r1, [r3, #0x1a]
guka_L26:
    strleb r0, [r5, #0xe]
    b guka_L31
guka_L27:
    mov r6, #0
    str r6, [sp]
    mov r2, #0x1e
    str r6, [sp, #4]
    mov r0, r10
    mov r1, r4
    sub r3, r2, #0x1f
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    mov r0, r4
    bl _Z16GetUnitPitchSideP4Unit
    cmp r0, #0
    mov r0, r4
    bne guka_L28
    mov r1, r6
    mov r2, r6
    b guka_L29
guka_L28:
    mov r2, r6
    mov r1, #4
guka_L29:
    bl _ZN4Unit12setDirectionEhi
guka_L30:
    mov r0, #1
    strb r0, [r5, #0xe]
guka_L31:
    ldr r0, [r4, #0x84]
    mov r6, #0
    ldrb r3, [r0, #0x1a]
    ldrb r2, [r0, #0x1d]
    ldr r0, =g3DFieldSprite
    mov r1, r4
    str r6, [sp]
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitihb
guka_L32:
    mov r0, r9
    bl _ZN4Unit10getTeamIdxEv
    cmp r0, #0
    mov r1, #1
    movne r1, #0
    mov r0, r10
    bl _ZN9CUtilGame16getTeamPitchSideEi
    mov r4, r0
    mov r0, r9
    bl _Z14GetUnitTeamIdxP4Unit
    mov r1, r0
    ldr r0, =gLogicThink
    bl _ZN11CLogicThink17getTeamMatchStatsEi
    ldr r1, =gGameData
    mov r6, r0
    ldrb r0, [r1, #0x8f]
    cmp r0, #2
    movls r0, #1
    bls guka_L37
    cmp r0, #3
    blo guka_L33
    cmp r0, #5
    movls r0, #2
    bls guka_L37
guka_L33:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #6
    blo guka_L34
    cmp r0, #8
    movls r0, #3
    bls guka_L37
guka_L34:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #9
    blo guka_L35
    cmp r0, #0xb
    movls r0, #4
    bls guka_L37
guka_L35:
    ldr r0, =gGameData
    ldrb r0, [r0, #0x8f]
    cmp r0, #0xc
    blo guka_L36
    cmp r0, #0xe
    movls r0, #5
    bls guka_L37
guka_L36:
    mvn r0, #0
guka_L37:
    cmp r0, #5
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r0, [r5, #0xf]
    tst r0, #0x10
    beq guka_L39
    mov r5, #0xc8
    mov r0, r10
    mov r1, r4
    mov r3, r5
    add r2, r8, #0x18
    bl _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
    cmp r0, #0
    bne guka_L38
    mov r0, r10
    mov r1, r4
    mov r3, r5
    add r2, r8, #0x20
    bl _ZN9CUtilGame25isInPenaltyAreaWithMarginEiP18SUnitFieldPresencei
    cmp r0, #0
    addeq sp, sp, #0x20
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
guka_L38:
    ldrb r0, [r6, #0xb]
    add sp, sp, #0x20
    add r0, r0, #1
    strb r0, [r6, #0xb]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
guka_L39:
    ldrb r0, [r6, #0xb]
    add r0, r0, #1
    strb r0, [r6, #0xb]
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::resetBallAndUnitsForSetPiece(Unit *unit, int zoneIdx, BOOL flag)
{
    (void)unit; (void)zoneIdx; (void)flag;
}
#else
asm void CUtilGame::resetBallAndUnitsForSetPiece(Unit *unit, int zoneIdx, BOOL flag)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0x10
    mov r8, r2
    ldr r2, [r8, #0x88]
    mov r9, r1
    ldrb r5, [r2, #0x84]
    ldrb r0, [r2, #0x85]
    add r1, r2, #0x34
    mov r7, r3
    cmp r5, r0
    add r6, r1, r5, lsl #3
    ldr r1, [r8, #0x84]
    bge rbus_L1
    add r4, sp, #0
rbus_L0:
    ldmia r1, {r3, r12}
    ldr r10, [r6, #4]
    ldr lr, [r6]
    mov r0, r9
    mov r1, r4
    mov r2, r7
    str r3, [sp]
    str r12, [sp, #4]
    str lr, [sp, #8]
    str r10, [sp, #0xc]
    bl _Z20IsPointInsideGoalBoxll
    cmp r0, #0
    ldrne r1, [sp, #0x30]
    addne sp, sp, #0x10
    movne r0, #1
    strne r5, [r1]
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    ldr r0, [r8, #0x88]
    mov r1, r6
    ldrb r0, [r0, #0x85]
    add r5, r5, #1
    add r6, r6, #8
    cmp r5, r0
    blt rbus_L0
rbus_L1:
    mov r0, #0
    add sp, sp, #0x10
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setBallHolderForSetPiece(Unit *unit, int zoneIdx, BOOL flag)
{
    (void)unit; (void)zoneIdx; (void)flag;
}
#else
asm void CUtilGame::setBallHolderForSetPiece(Unit *unit, int zoneIdx, BOOL flag)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, lr}
    ldrh r0, [sp, #0x20]
    ldr r5, =FX_SinCosTable_
    ldr r4, [sp, #0x28]
    mov r0, r0, asr #4
    mov r6, r0, lsl #1
    add r0, r6, #1
    mov r6, r6, lsl #1
    mov r0, r0, lsl #1
    ldrsh r8, [r5, r6]
    ldrsh lr, [r5, r0]
    ldr r12, [sp, #0x24]
    smull r6, r5, r4, r8
    smull r0, r7, r12, lr
    adds r9, r0, #0x800
    smull r0, r8, r12, r8
    adc r7, r7, #0
    adds r0, r0, #0x800
    mov r9, r9, lsr #0xc
    orr r9, r9, r7, lsl #20
    add r12, r2, r9
    smull r7, lr, r4, lr
    adc r9, r8, #0
    adds r8, r7, #0x800
    adc r7, lr, #0
    adds r4, r6, #0x800
    mov r6, r0, lsr #0xc
    mov r0, r8, lsr #0xc
    orr r6, r6, r9, lsl #20
    orr r0, r0, r7, lsl #20
    add r7, r3, r6
    add r6, r2, r0
    adc r0, r5, #0
    mov r2, r4, lsr #0xc
    orr r2, r2, r0, lsl #20
    add r0, r3, r2
    str r12, [r1]
    str r7, [r1, #4]
    str r6, [r1, #8]
    str r0, [r1, #0xc]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::setupSetPieceBallPos(Unit *unit, int zoneIdx)
{
    (void)unit; (void)zoneIdx;
}
#else
asm void CUtilGame::setupSetPieceBallPos(Unit *unit, int zoneIdx)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    sub sp, sp, #0x20
    ldr r2, =gBall
    mov r6, r0
    ldrb r0, [r2, #0x5b]
    mov r4, #0
    mov r5, r1
    tst r0, #1
    movne r0, #1
    moveq r0, r4
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, =gBall
    ldr r0, [r0, #0x48]
    cmp r0, #0
    movge r0, #1
    movlt r0, #0
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    ldr r0, =gBall
    mov r1, #0x400000
    ldrh r2, [r0, #0x52]
    add r7, sp, #0x10
    stmia sp, {r2, r4}
    str r1, [sp, #8]
    ldmia r0, {r2, r3}
    mov r0, r6
    mov r1, r7
    bl _ZN9CUtilGame24setBallHolderForSetPieceEP4Unitii
    mov r0, r6
    mov r1, r7
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame18triggerShootBattleEP4UnitS1_
    cmp r0, #0
    addne sp, sp, #0x20
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, pc}
    add r12, sp, #0xc
    mov r0, r6
    mov r1, r7
    mov r2, r5
    mov r3, r4
    str r12, [sp]
    bl _ZN9CUtilGame28resetBallAndUnitsForSetPieceEP4Unitii
    add sp, sp, #0x20
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
void CUtilGame::assignPassInterceptors(Unit *passer, BallState *ball)
{
    (void)passer; (void)ball;
}
#else
asm void CUtilGame::assignPassInterceptors(Unit *passer, BallState *ball)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x44
    ldr r4, =gBall
    mvn r3, #0
    str r3, [sp, #0x14]
    ldrb r3, [r4, #0x5b]
    mov r9, r0
    ldr r0, [sp, #0x14]
    tst r3, #1
    sub r7, r0, #0x80000000
    movne r0, #1
    moveq r0, #0
    cmp r0, #0
    str r1, [sp, #0xc]
    mov r8, r2
    addne sp, sp, #0x44
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldr r0, =gBallTargetPos
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    addne sp, sp, #0x44
    movne r0, #0
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    add r4, sp, #0x24
    ldr r1, =gBall
    mov r0, r9
    mov r2, r4
    bl _ZN9CUtilGame18calcBallLandingPosEP9BallStateP8FieldPos
    ldr r1, =gBallLaunchPos
    mov r2, r4
    mov r0, r9
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    mov r11, r0
    ldr r0, =gBall
    mov r6, #0
    ldrh r1, [r0, #0x52]
    mov r0, #0x400000
    ldr r3, =gBall
    stmia sp, {r1, r6}
    str r0, [sp, #8]
    ldr r1, =gBall
    ldr r3, [r3, #4]
    ldr r2, [r1]
    mov r0, r9
    add r1, sp, #0x34
    bl _ZN9CUtilGame24setBallHolderForSetPieceEP4Unitii
    add r4, sp, #0x1c
    b api_L2
api_L0:
    ldr r1, [sp, #0xc]
    mov r0, r9
    mov r2, r6
    bl _ZN9CUtilGame16getThinkTeamUnitEii
    movs r5, r0
    ldrnesh r1, [r5, #0x94]
    cmpne r8, r1
    beq api_L1
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq api_L1
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame16isUnitStaminaLowEP4Unit
    cmp r0, #0
    bne api_L1
    add r0, sp, #0x18
    str r0, [sp]
    mov r0, r9
    add r1, sp, #0x34
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame28resetBallAndUnitsForSetPieceEP4Unitii
    cmp r0, #0
    beq api_L1
    ldr r1, =gBallLaunchPos
    mov r0, r9
    mov r2, r4
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, r11
    blt api_L1
    ldr r1, =gBall
    ldr r1, [r1, #0x38]
    bl FX_Div
    ldr r1, =gBall
    smull r12, r10, r0, r0
    ldr r3, [r1, #0x3c]
    smull r2, r1, r3, r0
    adds r3, r12, #0x800
    adc r0, r10, #0
    mov r10, r3, lsr #0xc
    orr r10, r10, r0, lsl #20
    ldr r0, =0x00009CCD
    mov r3, r10, asr #0x1f
    umull lr, r12, r10, r0
    ldr r0, =0x00009CCD
    mla r12, r3, r0, r12
    adds r3, lr, #0x800
    adc r0, r12, #0
    adds r2, r2, #0x800
    mov r3, r3, lsr #0xc
    orr r3, r3, r0, lsl #20
    adc r1, r1, #0
    mov r2, r2, lsr #0xc
    add r0, r3, r3, lsr #31
    orr r2, r2, r1, lsl #20
    sub r0, r2, r0, asr #1
    cmp r0, #0x10000
    bgt api_L1
    ldr r1, =gBallTargetPos
    mov r0, r9
    mov r2, r4
    bl _ZN9CUtilGame17calcFieldDistanceEPvS0_
    cmp r0, r7
    bge api_L1
    ldrsh r1, [r5, #0x94]
    mov r7, r0
    ldr r0, [sp, #0x20]
    str r1, [sp, #0x14]
    ldr r1, [sp, #0x1c]
    str r0, [sp, #0x30]
    ldr r0, [sp, #0x18]
    str r1, [sp, #0x2c]
    str r0, [sp, #0x10]
api_L1:
    add r6, r6, #1
api_L2:
    cmp r6, #0xb
    blt api_L0
    ldr r0, [sp, #0x14]
    mov r5, #0
    cmp r0, #0
    addlt sp, sp, #0x44
    movlt r0, r5
    ldmltfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    bl _Z7GetUniti
    movs r4, r0
    beq api_L4
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame23canUnitInterceptPassNowEP4Unit
    cmp r0, #0
    bne api_L3
    mov r0, r9
    mov r1, r4
    bl _ZN9CUtilGame24assignUnitLooseBallChaseEP4Unit
    add sp, sp, #0x44
    mov r0, r5
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
api_L3:
    add r0, sp, #0x2c
    stmia sp, {r0, r5}
    mov r2, #0x12
    mov r0, r9
    mov r1, r4
    str r5, [sp, #8]
    sub r3, r2, #0x13
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
    ldr r1, [r4, #0x88]
    ldr r0, [sp, #0x10]
    ldr r5, =gBall
    strh r0, [r1, #0x86]
    ldr r1, [sp, #0x30]
    mov r0, r9
    str r1, [sp]
    ldr r3, [sp, #0x2c]
    ldmia r5, {r1, r2}
    bl _ZN9CUtilGame19calcApproxCoordDistEllll
    mov r2, r0
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame21onShootEventTriggeredEP4Unit
    ldr r1, [r4, #0x88]
    strh r0, [r1, #0x28]
api_L4:
    mov r0, #1
    add sp, sp, #0x44
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

void CUtilGame::resetUnitAfterEncount(Unit *unit)
{
    if (IsUnitBallHolder(unit)) {
        setUnitThinkTarget(unit, 0x19, -1, 0, 0, 0);
    } else {
        setUnitThinkTarget(unit, 0x0A, -1, 0, 0, 0);
    }
    unit->thinkState->targetUnitIdx = -1;
}

void CUtilGame::clearAllUnitTargets(void)
{
    for (int i = 0; i < 32; i++) {
        Unit *u = GetUnit(i);
        if (u != NULL) {
            u->thinkState->targetUnitIdx = -1;
        }
    }
}

void CUtilGame::invalidateOffsideLines(void)
{
    for (int i = 0; i < 2; i++) {
        this->cachedOffsideLineY[i] = (fx32)0x80000000;
    }
}

void CUtilGame::clearAllUnitFieldFlags(void)
{
    for (int i = 0; i < 32; i++) {
        Unit *u = GetUnit(i);
        if (u != NULL) {
            u->removeFieldFlags(0x3000);
        }
    }
}

#ifdef NONMATCHING
void CUtilGame::onSetPieceBallActivated(void)
{

}
#else
asm void CUtilGame::onSetPieceBallActivated(void)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0xc
    mov r10, r0
    bl _ZN9CUtilGame16isCutsceneActiveEv
    cmp r0, #0
    bne ospb_L4
    mov r8, #0
    mov r6, r8
    mov r5, #2
    mvn r4, #0
    mov r11, #1
    mov r7, #0x10
    b ospb_L3
ospb_L0:
    mov r0, r8
    bl _Z7GetUniti
    movs r9, r0
    beq ospb_L2
    bl _ZN4Unit9isOnFieldEv
    cmp r0, #0
    beq ospb_L2
    mov r0, r9
    mov r1, r7
    bl _ZN4Unit14addStatusFlagsEt
    mov r0, r9
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    bne ospb_L2
    mov r0, r9
    bl _ZN4Unit14getThinkActionEv
    cmp r0, #2
    beq ospb_L1
    str r6, [sp]
    str r6, [sp, #4]
    mov r0, r10
    mov r1, r9
    mov r2, r5
    mov r3, r4
    str r6, [sp, #8]
    bl _ZN9CUtilGame18setUnitThinkTargetEP4Unitiiiii
ospb_L1:
    mov r0, r10
    mov r1, r9
    mov r2, r11
    bl _ZN9CUtilGame20resetUnitThinkActionEP4Uniti
ospb_L2:
    add r8, r8, #1
ospb_L3:
    cmp r8, #0x20
    blt ospb_L0
ospb_L4:
    ldr r4, =gBall
    ldr r0, [r4, #0x4c]
    bl _Z7GetUniti
    movs r5, r0
    beq ospb_L5
    mov r0, r4
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    bne ospb_L5
    ldrb r2, [r4, #0x5e]
    mov r0, r10
    mov r1, r5
    str r2, [sp]
    ldrb r3, [r4, #0x58]
    mov r2, r4
    bl _ZN9CUtilGame14onBallLaunchedEP4UnitP9BallStateii
ospb_L5:
    mov r5, #0
    add r4, r10, #0xa4
    b ospb_L7
ospb_L6:
    add r0, r4, r5, lsl #3
    bl _Z18InvalidateFieldPosPv
    add r5, r5, #1
ospb_L7:
    cmp r5, #2
    blt ospb_L6
    mov r4, #0
    b ospb_L9
ospb_L8:
    mov r0, r10
    mov r1, r4
    bl _ZN9CUtilGame20getUnitDefensePosPtrEi
    bl _Z18InvalidateFieldPosPv
    add r4, r4, #1
ospb_L9:
    cmp r4, #5
    blt ospb_L8
    ldr r1, =gBall
    mov r0, r10
    ldrb r1, [r1, #0x5e]
    bl _ZN9CUtilGame24isZoneFreeKickOrGoalKickEi
    cmp r0, #0
    bne ospb_L11
    bl _Z19IsWirelessMatchModev
    cmp r0, #0
    beq ospb_L10
    ldr r0, =gWirelessUtil
    ldrb r0, [r0, #0x64]
    cmp r0, #0
    beq ospb_L11
ospb_L10:
    mov r0, #1
    str r0, [r10, #0x1e8]
ospb_L11:
    mov r0, r10
    bl _ZN9CUtilGame23resetSetPieceTimerStateEv
    add sp, sp, #0xc
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::checkUnitCollision(Unit *a, Unit *b, fx32 *outDist)
{
    if (a->companionIdx == b->companionIdx) {
        return FALSE;
    }
    SUnitFieldPresence *fpB = b->fieldPresence;
    SUnitFieldPresence *fpA = a->fieldPresence;
    fx32 dx = fpA->pos.x - fpB->pos.x;
    if (dx < 0) {
        dx = -dx;
    }
    fx32 dy = fpA->pos.y - fpB->pos.y;
    if (dy < 0) {
        dy = -dy;
    }
    if (dx > 0xC000 || dy > 0xC000) {
        return FALSE;
    }
    fx32 dist = calcApproxDist(dx, dy);
    if (dist >= 0xC000) {
        return FALSE;
    }
    if (outDist != NULL) {
        *outDist = dist;
    }
    return TRUE;
}
#else
asm BOOL CUtilGame::checkUnitCollision(Unit *a, Unit *b, fx32 *outDist)
{
    stmfd sp!, {r4, lr}
    ldrsh lr, [r1, #0x94]
    ldrsh r12, [r2, #0x94]
    mov r4, r3
    cmp lr, r12
    moveq r0, #0
    ldmeqfd sp!, {r4, pc}
    ldr r3, [r2, #0x84]
    ldr r12, [r1, #0x84]
    ldr r2, [r3]
    ldr r1, [r12]
    ldr r3, [r3, #4]
    subs r1, r1, r2
    ldr r2, [r12, #4]
    rsbmi r1, r1, #0
    subs r2, r2, r3
    rsbmi r2, r2, #0
    cmp r1, #0xc000
    cmple r2, #0xc000
    movgt r0, #0
    ldmgtfd sp!, {r4, pc}
    bl _ZN9CUtilGame14calcApproxDistEll
    cmp r0, #0xc000
    movge r0, #0
    ldmgefd sp!, {r4, pc}
    cmp r4, #0
    strne r0, [r4]
    mov r0, #1
    ldmfd sp!, {r4, pc}
}
#endif

BOOL CUtilGame::isUnitCollidingWithAny(Unit *unit)
{
    if (unit == NULL) {
        return FALSE;
    }
    for (int i = 0; i < 22; i++) {
        Unit *other = getThinkUnitBySlot(i);
        if (other != NULL && checkUnitCollision(unit, other, NULL)) {
            return TRUE;
        }
    }
    return FALSE;
}

BOOL CUtilGame::isUnitNearPos(int excludeUnitIdx, fx32 x, fx32 y)
{
    for (int i = 0; i < 22; i++) {
        Unit *u = getThinkUnitBySlot(i);
        if (u != NULL && u->companionIdx != excludeUnitIdx) {
            SUnitFieldPresence *fp = u->fieldPresence;
            fx32 dx = fp->pos.x - x;
            if (dx < 0) {
                dx = -dx;
            }
            fx32 dy = fp->pos.y - y;
            if (dy < 0) {
                dy = -dy;
            }
            if (dx <= 0xC000 && dy <= 0xC000 && calcApproxDist(dx, dy) < 0xC000) {
                return TRUE;
            }
        }
    }
    return FALSE;
}

#ifdef NONMATCHING
BOOL CUtilGame::isShootActionState(int action)
{
    return action == 4 || action == 5 || action == 8;
}
#else
asm BOOL CUtilGame::isShootActionState(int action)
{
    sub r2, r1, #4
    cmp r2, #4
    mov r0, #0
    bxhi lr
    mov r1, #1
    mov r2, r1, lsl r2
    tst r2, #0x13
    movne r0, r1
    bx lr
}
#endif

#ifdef NONMATCHING
void CUtilGame::resetAllUnitSprites(void)
{
    int visIdx = 0;
    for (int i = 0; i < 22; i++) {
        if (GetUnit(i) != NULL) {
            g3DFieldSprite->setUnitVisibility(visIdx, FALSE);
            visIdx++;
        }
    }
}
#else
asm void CUtilGame::resetAllUnitSprites(void)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r7, #0
    mov r6, r7
    mov r5, r7
    ldr r4, =g3DFieldSprite
    b raus_L2
raus_L0:
    mov r0, r6
    bl _Z7GetUniti
    cmp r0, #0
    beq raus_L1
    ldr r0, [r4]
    mov r1, r7
    mov r2, r5
    bl _ZN14C3DFieldSprite17setUnitVisibilityEii
    add r7, r7, #1
raus_L1:
    add r6, r6, #1
raus_L2:
    cmp r6, #0x16
    blt raus_L0
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::getUnitMoveTargetPos(Unit *unit, FieldPos *outPos)
{
    const SThinkActionData *actionData = getUnitThinkActionData(unit);
    if (UnitHasWaypoints(unit)) {
        SUnitThinkState *ts = unit->thinkState;
        outPos->x = ts->waypoints[ts->waypointIdx].x;
        outPos->z = ts->waypoints[ts->waypointIdx].y;
        return TRUE;
    }
    return calcActionDestination(unit, actionData, outPos);
}
#else
asm BOOL CUtilGame::getUnitMoveTargetPos(Unit *unit, FieldPos *outPos)
{
    stmfd sp!, {r3, r4, r5, r6, r7, lr}
    mov r6, r1
    mov r7, r0
    mov r4, r2
    bl _ZN9CUtilGame22getUnitThinkActionDataEP4Unit
    mov r5, r0
    mov r0, r6
    bl _Z16UnitHasWaypointsPK4Unit
    cmp r0, #0
    beq gumt_L0
    ldr r1, [r6, #0x88]
    mov r0, #1
    ldrb r2, [r1, #0x84]
    add r3, r1, #0x34
    ldr r1, [r3, r2, lsl #3]
    add r2, r3, r2, lsl #3
    str r1, [r4]
    ldr r1, [r2, #4]
    str r1, [r4, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
gumt_L0:
    mov r0, r7
    mov r1, r6
    mov r2, r5
    mov r3, r4
    bl _ZN9CUtilGame21calcActionDestinationEP4UnitPK16SThinkActionDataP8FieldPos
    ldmfd sp!, {r3, r4, r5, r6, r7, pc}
}
#endif

void CUtilGame::applyUnitStunAndReleaseBall(u16 unitNo, int stunTime, BOOL setFlag)
{
    Unit *u = FindActiveUnitByNo(unitNo, 0);
    if (u == NULL) {
        return;
    }
    setUnitActionState(u, stunTime, setFlag, TRUE, TRUE);
    releaseBallFromUnit(u, FALSE);
}

#ifdef NONMATCHING
void CUtilGame::setUnitActionState(Unit *unit, int duration, int arg3, int arg4, int arg5)
{
    (void)unit; (void)duration; (void)arg3; (void)arg4; (void)arg5;
}
#else
asm void CUtilGame::setUnitActionState(Unit *unit, int duration, int arg3, int arg4, int arg5)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    movs r6, r1
    mov r5, r2
    mov r4, r3
    ldmeqfd sp!, {r4, r5, r6, r7, r8, pc}
    cmp r5, #0
    beq suas_L3
    ldr r0, [sp, #0x1c]
    cmp r0, #0
    beq suas_L0
    ldr r0, [r6, #0x90]
    tst r0, #0x20
    beq suas_L0
    ldr r0, =gLogicThink
    mov r1, #0x38
    bl _ZN11CLogicThink14getCommandInfoEi
    mov r1, r0
    mov r0, #0x64
    mul r0, r5, r0
    ldrb r1, [r1, #6]
    bl _s32_div_f
    mov r0, r0, lsl #0x10
    mov r5, r0, lsr #0x10
suas_L0:
    ldrb r0, [sp, #0x18]
    cmp r0, #0
    beq suas_L1
    mov r0, r6
    bl _Z16IsUnitBallHolderP4Unit
    cmp r0, #0
    beq suas_L1
    ldr r8, =gBall
    mvn r0, #0
    str r0, [r8, #0x48]
    ldrsh r2, [r6, #0x94]
    mov r1, #0x80000000
    mov r0, r8
    str r2, [r8, #0x4c]
    str r1, [r8, #0x18]
    str r1, [r8, #0x1c]
    ldr r2, [r8]
    mov r1, #1
    str r2, [r8, #0xc]
    ldr r2, [r8, #4]
    str r2, [r8, #0x10]
    ldr r2, [r8, #8]
    str r2, [r8, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r7, #0
    mov r0, r8
    mov r1, r7
    bl _ZN9BallState13setBallLockedEi
    str r7, [r8, #0x34]
    str r7, [r8, #0x38]
    str r7, [r8, #0x3c]
    str r7, [r8, #0x30]
    str r7, [r8, #0x40]
    strb r7, [r8, #0x5c]
    strh r7, [r8, #0x54]
suas_L1:
    ldr r1, [r6, #0x88]
    ldrh r0, [r1, #0x1e]
    cmp r5, r0
    strhih r5, [r1, #0x1e]
    ldr r1, [r6, #0x88]
    ldrsh r0, [r1, #0x26]
    cmp r5, r0
    strgth r5, [r1, #0x26]
    cmp r4, #0
    mov r0, r6
    mov r1, #0x100
    beq suas_L2
    bl _ZN4Unit13addFieldFlagsEt
    b suas_L5
suas_L2:
    b suas_L4
suas_L3:
    ldr r0, [r6, #0x88]
    mov r3, #0
    strh r3, [r0, #0x1e]
    ldr r2, [r6, #0x88]
    mov r0, r6
    mov r1, #0x100
    strh r3, [r2, #0x26]
suas_L4:
    bl _ZN4Unit16removeFieldFlagsEt
suas_L5:
    ldr r1, [r6, #0x88]
    mov r0, #0
    str r0, [r1, #0x14]
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

void CUtilGame::setUnitFreezeTimer(Unit *unit, int freezeTime)
{
    if (unit == NULL) {
        return;
    }
    if (freezeTime != 0) {
        if (freezeTime > unit->thinkState->freezeTimer) {
            unit->thinkState->freezeTimer = (s16)freezeTime;
        }
        unit->addFieldFlags(0x100);
    } else {
        unit->thinkState->freezeTimer = 0;
        unit->removeFieldFlags(0x100);
    }
}

BOOL CUtilGame::isUnitExemptFromEncount(Unit *unit)
{
    if (unit == NULL || !isEffectiveGoalkeeper(unit) || !isUnitInPenaltyArea(unit)) {
        return FALSE;
    }
    if (this->keeperEncountBlocked != 0) {
        return FALSE;
    }
    return !UnitHasWaypoints(unit);
}
