// clang-format off
#include "CUtilGame.hpp"
#include "C3DFieldSprite.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "GameData.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN9CUtilGame20getPossessionTeamIdxEv(void);
void _ZN9CUtilGame16getTeamPitchSideEi(void);
void _Z20GetOppositePitchSidei(void);
void _ZN9CUtilGame18getFieldAreaBoundsEii(void);
void _ZN9BallState12setBallStateEi(void);
void _ZN9BallState14setBallStoppedEi(void);
void _ZN9BallState13setBallLockedEi(void);
void _ZN9CUtilGame17resetMatchRecordsEv(void);
void _ZN9CUtilGame14getBallZoneIdxEv(void);
void _ZN9CUtilGame14initUnitModelsEv(void);
void _ZN9CUtilGame19getMatchRuleTargetXEi(void);
void _ZN9CUtilGame19getMatchRuleTargetYEi(void);
void _Z17IsFieldPosInvalidPKv(void);
void _ZN9CUtilGame22clampPosInsetFromFieldEP8FieldPosl(void);
void _Z14GetUserTeamIdxv(void);
void _Z17FlipFieldPositionPv(void);
void _Z18IsTeamAttackingTopi(void);
void _ZN9CUtilGame28getCurrentPkOrSetPieceKickerEi(void);
void _ZN9CUtilGame19placeUnitBehindBallEP4Unitl(void);
void _ZN9CUtilGame15getPkKickerListEiPti(void);
void _Z18FindActiveUnitByNoii(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit12isGoalkeeperEv(void);
void _Z19GetTeamByWirelessIdi(void);
void _ZN9CUtilGame18faceUnitTowardBallEP4Unit(void);
void _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib(void);
extern int gPkColOffsets[10];
extern int gPkRowOffsets[10];
extern fx32 gPkSpotPosY;
}
#endif

#ifdef NONMATCHING
void CUtilGame::setupKickoffOrPkPositions(BOOL isRestart)
{
    int possTeam = getPossessionTeamIdx();
    BallState *ball = &gBall;
    const stRectFx32 *bounds = &gFieldBounds;
    fx32 *goalArea = getFieldAreaBounds(2, GetOppositePitchSide(getTeamPitchSide(possTeam)));
    if (isRestart) {
        return;
    }

    ball->pos.x = 0;
    ball->pos.y = 0;
    ball->pos.z = 0;
    ball->targetX = (fx32)0x80000000;
    ball->targetZ = (fx32)0x80000000;
    ball->ownerUnitIdx = -1;
    ball->lastOwnerUnitIdx = -1;
    ball->setBallState(0);
    ball->inFlight = 0;
    ball->passFlag = 0;
    ball->bounceFlag = 0;
    ball->shootFlag = 0;
    ball->spinAngleStep = 0;
    ball->ownerUnitIdx = -1;
    ball->lastOwnerUnitIdx = -1;
    ball->flightHeight = 0;
    ball->vel.x = 0;
    ball->vel.z = 0;
    ball->vel.y = 0;
    ball->groundFlag = 0;
    ball->setBallStopped(TRUE);
    ball->pos.x = 0;
    ball->pos.y = 0;

    gUtilGame->resetMatchRecords();

    switch (getBallZoneIdx()) {
    case 1:
        initUnitModels();
        ball->pos.x = getMatchRuleTargetX(possTeam);
        ball->pos.y = getMatchRuleTargetY(possTeam);
        break;
    case 2:
    case 3:
        if (!IsFieldPosInvalid(setPieceSpotPos)) {
            clampPosInsetFromField((FieldPos *)setPieceSpotPos, FX32_ONE);
            ball->resetMotion();
            ball->pos.x = setPieceSpotPos[0];
            ball->pos.y = setPieceSpotPos[1];
        } else {
            initUnitModels();
        }
        break;
    case 4:
    case 8:
        ball->resetMotion();
        ball->pos.x = gPkSpotPos[possTeam].x;
        ball->pos.y = gPkSpotPos[possTeam].z;
        if (GetUserTeamIdx() != 0) {
            FlipFieldPosition(&ball->pos);
        }
        break;
    case 5:
        ball->resetMotion();
        ball->pos.x = ball->outOfBoundsPos.x;
        ball->pos.y = ball->outOfBoundsPos.z;
        if (ball->outOfBoundsPos.x < gFieldEnvData.fieldOrigin[0]) {
            ball->pos.x = bounds->x0 - FX32_CONST(8.0);
        } else {
            ball->pos.x = bounds->x1 + FX32_CONST(8.0);
        }
        break;
    case 6:
        ball->resetMotion();
        if (!IsTeamAttackingTop(possTeam)) {
            ball->pos.x = goalArea[2];
            ball->pos.y = goalArea[1];
        } else {
            ball->pos.x = goalArea[0];
            ball->pos.y = goalArea[3];
        }
        break;
    case 7:
        ball->resetMotion();
        if (ball->outOfBoundsPos.x < gFieldEnvData.fieldOrigin[0]) {
            ball->pos.x = bounds->x0 + FX32_CONST(3.0);
        } else {
            ball->pos.x = bounds->x1 - FX32_CONST(3.0);
        }
        if (!IsTeamAttackingTop(possTeam)) {
            ball->pos.y = bounds->z0 + FX32_CONST(3.0);
        } else {
            ball->pos.y = bounds->z1 - FX32_CONST(3.0);
        }
        break;
    }
}
#else
asm void CUtilGame::setupKickoffOrPkPositions(BOOL isRestart)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    mov r9, r0
    mov r4, r1
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r6, r0
    mov r0, r9
    mov r1, r6
    ldr r7, =gBall
    ldr r8, =gFieldBounds
    bl _ZN9CUtilGame16getTeamPitchSideEi
    bl _Z20GetOppositePitchSidei
    mov r2, r0
    mov r0, r9
    mov r1, #2
    bl _ZN9CUtilGame18getFieldAreaBoundsEii
    mov r5, r0
    cmp r4, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r4, #0
    str r4, [r7]
    str r4, [r7, #4]
    mov r10, #0x80000000
    str r4, [r7, #8]
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    sub r11, r10, #0x80000001
    str r11, [r7, #0x48]
    mov r0, r7
    mov r1, r4
    str r11, [r7, #0x4c]
    bl _ZN9BallState12setBallStateEi
    strb r4, [r7, #0x5c]
    strb r4, [r7, #0x5e]
    strb r4, [r7, #0x59]
    strb r4, [r7, #0x5f]
    strh r4, [r7, #0x54]
    str r11, [r7, #0x48]
    str r11, [r7, #0x4c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x34]
    str r4, [r7, #0x3c]
    mov r11, #1
    str r4, [r7, #0x38]
    mov r0, r7
    mov r1, r11
    strb r4, [r7, #0x58]
    bl _ZN9BallState14setBallStoppedEi
    ldr r0, =gUtilGame
    str r4, [r7]
    ldr r0, [r0]
    str r4, [r7, #4]
    bl _ZN9CUtilGame17resetMatchRecordsEv
    mov r0, r9
    bl _ZN9CUtilGame14getBallZoneIdxEv
    cmp r0, #8
    addls pc, pc, r0, lsl #2
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    b case_1
    b case_2_3
    b case_2_3
    b case_4_8
    b case_5
    b case_6
    b case_7
    b case_4_8
case_1:
    mov r0, r9
    bl _ZN9CUtilGame14initUnitModelsEv
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame19getMatchRuleTargetXEi
    str r0, [r7]
    mov r0, r9
    mov r1, r6
    bl _ZN9CUtilGame19getMatchRuleTargetYEi
    str r0, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_2_3:
    add r0, r9, #0x74
    bl _Z17IsFieldPosInvalidPKv
    cmp r0, #0
    mov r0, r9
    bne case_2_3_invalid
    add r1, r9, #0x74
    mov r2, #0x1000
    bl _ZN9CUtilGame22clampPosInsetFromFieldEP8FieldPosl
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    ldr r1, [r7]
    mov r0, r7
    str r1, [r7, #0xc]
    ldr r2, [r7, #4]
    mov r1, r11
    str r2, [r7, #0x10]
    ldr r2, [r7, #8]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r11
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    strh r4, [r7, #0x54]
    ldr r0, [r9, #0x74]
    str r0, [r7]
    ldr r0, [r9, #0x78]
    str r0, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_2_3_invalid:
    bl _ZN9CUtilGame14initUnitModelsEv
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_4_8:
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    ldr r1, [r7]
    mov r0, r7
    str r1, [r7, #0xc]
    ldr r2, [r7, #4]
    mov r1, r11
    str r2, [r7, #0x10]
    ldr r2, [r7, #8]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r11
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    ldr r1, =gPkSpotPos
    strh r4, [r7, #0x54]
    ldr r0, =gPkSpotPosY
    ldr r1, [r1, r6, lsl #3]
    ldr r0, [r0, r6, lsl #3]
    str r1, [r7]
    str r0, [r7, #4]
    bl _Z14GetUserTeamIdxv
    cmp r0, #0
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r7
    bl _Z17FlipFieldPositionPv
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_5:
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    ldr r1, [r7]
    mov r0, r7
    str r1, [r7, #0xc]
    ldr r2, [r7, #4]
    mov r1, r11
    str r2, [r7, #0x10]
    ldr r2, [r7, #8]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r11
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    strh r4, [r7, #0x54]
    ldr r2, [r7, #0x28]
    ldr r0, =gFieldEnvData
    str r2, [r7]
    ldr r1, [r7, #0x2c]
    str r1, [r7, #4]
    ldr r0, [r0, #0xd4]
    cmp r2, r0
    ldrlt r0, [r8]
    sublt r0, r0, #0x8000
    strlt r0, [r7]
    ldrge r0, [r8, #8]
    addge r0, r0, #0x8000
    strge r0, [r7]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_6:
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    ldr r1, [r7]
    mov r0, r7
    str r1, [r7, #0xc]
    ldr r2, [r7, #4]
    mov r1, r11
    str r2, [r7, #0x10]
    ldr r2, [r7, #8]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r11
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    mov r0, r6
    strh r4, [r7, #0x54]
    bl _Z18IsTeamAttackingTopi
    cmp r0, #0
    ldreq r0, [r5, #8]
    streq r0, [r7]
    ldreq r0, [r5, #4]
    streq r0, [r7, #4]
    ldrne r0, [r5]
    strne r0, [r7]
    ldrne r0, [r5, #0xc]
    strne r0, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
case_7:
    str r10, [r7, #0x18]
    str r10, [r7, #0x1c]
    ldr r1, [r7]
    mov r0, r7
    str r1, [r7, #0xc]
    ldr r2, [r7, #4]
    mov r1, r11
    str r2, [r7, #0x10]
    ldr r2, [r7, #8]
    str r2, [r7, #0x14]
    bl _ZN9BallState14setBallStoppedEi
    mov r0, r7
    mov r1, r11
    bl _ZN9BallState13setBallLockedEi
    str r4, [r7, #0x34]
    str r4, [r7, #0x38]
    str r4, [r7, #0x3c]
    str r4, [r7, #0x30]
    str r4, [r7, #0x40]
    strb r4, [r7, #0x5c]
    strh r4, [r7, #0x54]
    ldr r0, =gFieldEnvData
    ldr r1, [r7, #0x28]
    ldr r0, [r0, #0xd4]
    cmp r1, r0
    ldrlt r0, [r8]
    addlt r0, r0, #0x3000
    ldrge r0, [r8, #8]
    subge r0, r0, #0x3000
    str r0, [r7]
    mov r0, r6
    bl _Z18IsTeamAttackingTopi
    cmp r0, #0
    ldreq r0, [r8, #4]
    addeq r0, r0, #0x3000
    streq r0, [r7, #4]
    ldrne r0, [r8, #0xc]
    subne r0, r0, #0x3000
    strne r0, [r7, #4]
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif

#ifdef NONMATCHING
#pragma optimization_level 2
void CUtilGame::setupPkTeamPositions(int teamIdx)
{
    fx32 originX = gFieldEnvData.fieldOrigin[0];
    fx32 originY = gFieldEnvData.fieldOrigin[1];
    int colOffsets[10] = { 0, 1, 0, 1, 2, 0, 1, 2, 0, 1 };
    int rowOffsets[10] = { 0, 0, 1, 1, 1, 2, 2, 2, 3, 3 };
    Unit *kicker;
    Unit *unit;
    int i;
    int slotIdx;
    BOOL isAttacking = FALSE;
    if (teamIdx == getPossessionTeamIdx()) {
        isAttacking = TRUE;
    }
    kicker = getCurrentPkOrSetPieceKicker(getPossessionTeamIdx());
    placeUnitBehindBall(kicker, -FX32_ONE);
    if (kicker == NULL) {
        return;
    }
    setPieceUnitIdx = (s8)kicker->companionIdx;

    u16 kickerIds[11];
    getPkKickerList(teamIdx, kickerIds, 11);

    slotIdx = 0;
    for (i = 0; i < 11; i++) {
        unit = FindActiveUnitByNo(kickerIds[i], FALSE);
        if (unit == NULL) {
            continue;
        }
        fx32 stepX;
        if (isAttacking) {
            if (unit->getRawUnitId() == kicker->getRawUnitId()) {
                continue;
            }
            stepX = FX32_CONST(20.0);
        } else {
            if (unit->isGoalkeeper()) {
                continue;
            }
            stepX = -FX32_CONST(20.0);
        }
        unit->fieldPresence->pos.x = originX + stepX * colOffsets[slotIdx] + stepX / 2;
        unit->fieldPresence->pos.y = originY + rowOffsets[slotIdx] * FX32_CONST(20.0) - FX32_CONST(26.0);
        if (gGameData.isWirelessMatch && GetTeamByWirelessId(0) != GetUserTeamIdx()) {
            FlipFieldPosition(&unit->fieldPresence->pos);
        }
        faceUnitTowardBall(unit);
        SUnitFieldPresence *fp = unit->fieldPresence;
        g3DFieldSprite->setUnitMotion(unit, fp->motionNo, fp->direction, false);
        slotIdx++;
    }
}
#pragma optimization_level reset
#else
asm void CUtilGame::setupPkTeamPositions(int teamIdx)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, lr}
    sub sp, sp, #0x74
    ldr r3, =gFieldEnvData
    ldr r5, =gPkColOffsets
    ldr r2, [r3, #0xd4]
    ldr r11, [r3, #0xd8]
    str r2, [sp, #4]
    add r4, sp, #0x4c
    mov r9, r0
    mov r6, r1
    ldmia r5!, {r0, r1, r2, r3}
    stmia r4!, {r0, r1, r2, r3}
    ldmia r5!, {r0, r1, r2, r3}
    stmia r4!, {r0, r1, r2, r3}
    ldmia r5, {r0, r1}
    stmia r4, {r0, r1}
    ldr r5, =gPkRowOffsets
    add r4, sp, #0x24
    ldmia r5!, {r0, r1, r2, r3}
    stmia r4!, {r0, r1, r2, r3}
    ldmia r5!, {r0, r1, r2, r3}
    stmia r4!, {r0, r1, r2, r3}
    ldmia r5, {r0, r1}
    stmia r4, {r0, r1}
    mov r0, r9
    mov r8, #0
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    cmp r6, r0
    mov r0, r9
    moveq r8, #1
    bl _ZN9CUtilGame20getPossessionTeamIdxEv
    mov r1, r0
    mov r0, r9
    bl _ZN9CUtilGame28getCurrentPkOrSetPieceKickerEi
    mov r4, r0
    mov r5, #0x1000
    rsb r5, r5, #0
    mov r0, r9
    mov r1, r4
    mov r2, r5
    bl _ZN9CUtilGame19placeUnitBehindBallEP4Unitl
    cmp r4, #0
    addeq sp, sp, #0x74
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrsh r7, [r4, #0x94]
    mov r0, r9
    mov r1, r6
    add r2, sp, #0xc
    mov r3, #0xb
    strb r7, [r9, #0x334]
    bl _ZN9CUtilGame15getPkKickerListEiPti
    mov r7, #0
    sub r0, r5, #0x13000
    mov r6, r7
    str r0, [sp, #8]
    b loop_cond
loop_body:
    mov r1, r6, lsl #1
    add r0, sp, #0xc
    ldrh r0, [r0, r1]
    mov r1, #0
    bl _Z18FindActiveUnitByNoii
    movs r5, r0
    beq loop_next
    cmp r8, #0
    beq check_gk
    bl _ZN4Unit12getRawUnitIdEv
    mov r10, r0
    mov r0, r4
    bl _ZN4Unit12getRawUnitIdEv
    cmp r10, r0
    beq loop_next
    mov r0, #0x14000
    b set_pos
check_gk:
    bl _ZN4Unit12isGoalkeeperEv
    cmp r0, #0
    bne loop_next
    ldr r0, [sp, #8]
set_pos:
    add r1, sp, #0x4c
    ldr r10, [r1, r7, lsl #2]
    ldr r1, [sp, #4]
    add r2, r0, r0, lsr #31
    mla r1, r0, r10, r1
    ldr r3, [r5, #0x84]
    add r0, r1, r2, asr #1
    str r0, [r3]
    add r0, sp, #0x24
    ldr r0, [r0, r7, lsl #2]
    ldr r1, [r5, #0x84]
    add r0, r0, r0, lsl #2
    add r0, r11, r0, lsl #14
    sub r0, r0, #0x1a000
    str r0, [r1, #4]
    ldr r0, =gGameData
    ldrb r0, [r0, #0x1a]
    cmp r0, #0
    beq no_flip
    mov r0, #0
    bl _Z19GetTeamByWirelessIdi
    mov r10, r0
    bl _Z14GetUserTeamIdxv
    cmp r10, r0
    beq no_flip
    ldr r0, [r5, #0x84]
    bl _Z17FlipFieldPositionPv
no_flip:
    mov r0, r9
    mov r1, r5
    bl _ZN9CUtilGame18faceUnitTowardBallEP4Unit
    ldr r0, [r5, #0x84]
    mov r1, r5
    ldrb r3, [r0, #0x1a]
    ldrb r2, [r0, #0x1d]
    mov r0, #0
    str r0, [sp]
    ldr r0, =g3DFieldSprite
    ldr r0, [r0]
    bl _ZN14C3DFieldSprite13setUnitMotionEP4Unitiib
    add r7, r7, #1
loop_next:
    add r6, r6, #1
loop_cond:
    cmp r6, #0xb
    blt loop_body
    add sp, sp, #0x74
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
