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

BOOL CUtilGame::isBallBounceableGround(int groundFlag)
{
    return (groundFlag == 4 || groundFlag == 5 || groundFlag == 6 ||
            groundFlag == 12 || groundFlag == 13 ||
            groundFlag == 16 || groundFlag == 17 || groundFlag == 18 || groundFlag == 19);
}

BOOL CUtilGame::isBallPassGroundType(int groundFlag)
{
    return (groundFlag == 1 || groundFlag == 10 || groundFlag == 11 ||
            groundFlag == 12 || groundFlag == 13);
}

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

BOOL CUtilGame::isBallClearOrThrowGround(int groundFlag)
{
    return (groundFlag == 3 || groundFlag == 6 || groundFlag == 11 || groundFlag == 13);
}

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
