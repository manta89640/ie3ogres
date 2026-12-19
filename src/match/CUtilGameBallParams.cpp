// clang-format off
#include "CUtilGame.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

void CUtilGame::setShootTargetPos(fx32 x, fx32 y)
{
    shootTargetPos[0] = x;
    shootTargetPos[1] = y;
}

void CUtilGame::setUnitOffensePos(int idx, fx32 x, fx32 y)
{
    fx32 *pos = getUnitOffensePosPtr(idx);
    pos[0] = x;
    pos[1] = y;
}

void CUtilGame::setUnitDefensePos(int idx, fx32 x, fx32 y)
{
    fx32 *pos = getUnitDefensePosPtr(idx);
    pos[0] = x;
    pos[1] = y;
}

#ifdef NONMATCHING
BOOL CUtilGame::isBallBounceableGround(int groundFlag)
{
    BOOL ret = FALSE;
    switch (groundFlag) {
    case 4:
    case 5:
    case 6:
    case 12:
    case 13:
    case 16:
    case 17:
    case 18:
    case 19:
        ret = TRUE;
        break;
    }
    return ret;
}
#else
asm BOOL CUtilGame::isBallBounceableGround(int groundFlag)
{
    sub r3, r1, #4
    cmp r3, #0xf
    mov r0, #0
    bxhi lr
    ldr r1, =0x0000f307
    mov r2, #1
    tst r1, r2, lsl r3
    movne r0, r2
    bx lr
}
#endif

#ifdef NONMATCHING
BOOL CUtilGame::isBallPassGroundType(int groundFlag)
{
    BOOL ret = FALSE;
    switch (groundFlag) {
    case 1:
    case 10:
    case 11:
    case 12:
    case 13:
        ret = TRUE;
        break;
    }
    return ret;
}
#else
asm BOOL CUtilGame::isBallPassGroundType(int groundFlag)
{
    sub r3, r1, #1
    cmp r3, #0xc
    mov r0, #0
    bxhi lr
    mov r2, #1
    add r1, r2, #0x1e00
    tst r1, r2, lsl r3
    movne r0, r2
    bx lr
}
#endif

BOOL CUtilGame::isBallGroundTypeCatchable(u8 groundFlag)
{
    return groundFlag == 9;
}

BOOL CUtilGame::isBallDribbleOrPassGround(int groundFlag)
{
    return groundFlag == 0 || groundFlag == 1;
}

BOOL CUtilGame::isBallSpecialShootGround(int groundFlag)
{
    return groundFlag == 17;
}

#ifdef NONMATCHING
BOOL CUtilGame::isBallClearOrThrowGround(int groundFlag)
{
    BOOL ret = FALSE;
    switch (groundFlag) {
    case 3:
    case 6:
    case 11:
    case 13:
        ret = TRUE;
        break;
    }
    return ret;
}
#else
asm BOOL CUtilGame::isBallClearOrThrowGround(int groundFlag)
{
    sub r3, r1, #3
    cmp r3, #0xa
    mov r0, #0
    bxhi lr
    ldr r1, =0x00000509
    mov r2, #1
    tst r1, r2, lsl r3
    movne r0, r2
    bx lr
}
#endif

BOOL CUtilGame::isBallCornerKickGround(int groundFlag)
{
    return groundFlag == 14;
}

void CUtilGame::finalizeBallPhysicsStep(BallState *ball)
{
    ballPhysics->vfunc14(ball);
}

fx32 CUtilGame::calcMaxBallSpeed(Unit *unit, int kickType)
{
    (void)unit;
    if (isBallPassGroundType(kickType) && !isBallBounceableGround(kickType)) {
        return FX32_CONST(40.0);
    }
    if (isBallCornerKickGround(kickType)) {
        return FX32_CONST(40.0);
    }
    if (!isBallBounceableGround(kickType)) {
        return FX32_CONST(50.0);
    }
    if (kickType == 5) {
        return FX32_CONST(100.0);
    }
    return FX32_CONST(65.0);
}

BOOL CUtilGame::isBallAboveHeadHeight(fx32 height)
{
    return height > FX32_CONST(6.0);
}

void CUtilGame::updateBallArcState(BallState *ball, int arg2)
{
    ballPhysics->vfunc10(ball, getBallZoneIdx(), arg2);
}

void CUtilGame::setTeamLastKickPos(Unit *unit, fx32 x, fx32 y)
{
    int teamIdx = GetUnitTeamIdx(unit);
    FieldPos *pos = (FieldPos *)teamLastKickPos;
    pos[teamIdx].x = x;
    pos[teamIdx].z = y;
}

void CUtilGame::setPassTargetState(int unitIdx, fx32 x, fx32 y, int arg4, u8 arg5, u8 arg6)
{
    if (unitIdx < 0 || x == (fx32)0x80000000 || y == (fx32)0x80000000) {
        clearPassTargetState();
        return;
    }
    passTargetUnitIdx = (s8)unitIdx;
    passTargetPos[0] = x;
    passTargetPos[1] = y;
    passTargetType = (u8)arg4;
    passTargetFlagA = arg5;
    passTargetFlagB = arg6;
}

void CUtilGame::clearPassTargetState(void)
{
    passTargetUnitIdx = -1;
    passTargetPos[0] = (fx32)0x80000000;
    passTargetPos[1] = (fx32)0x80000000;
    passTargetType = 0;
    passTargetFlagA = 0;
    passTargetFlagB = 0;
}
