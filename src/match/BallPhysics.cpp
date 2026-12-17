// clang-format off
#include "CUtilGame.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

struct SPackedBytePair {
    u16 raw;

    u8 getHighByte(void);
    u8 getLowByte(void);
};

BOOL SFieldEnvData::hasAnyPitchWall(void)
{
    return (this->wallFlags & 0xF) != 0;
}

BOOL SFieldEnvData::hasPitchWall(int side)
{
    return (this->wallFlags & (1 << side)) != 0;
}

u8 SPackedBytePair::getHighByte(void)
{
    return (u8)(this->raw >> 8);
}

u8 SPackedBytePair::getLowByte(void)
{
    return (u8)(this->raw & 0xFF);
}

BOOL CUtilGame::sampleBallTrajectoryArc(FieldPos *outPoints, int segments, BallState *ball, BOOL applyHeight)
{
    if (ball->launchPos.x <= (fx32)0x80000000 || ball->targetX <= (fx32)0x80000000 || ball->noArcFlag != 0 || ball->vel.y <= 0) {
        return FALSE;
    }
    fx32 cosAngle = FX_CosIdx(ball->moveAngle);
    fx32 slopeRatio = (ball->vel.y != 0) ? FX_Div(ball->vel.z, ball->vel.y) : 0;
    if (!applyHeight && cosAngle == 0) {
        return FALSE;
    }
    fx32 gravityCoeff = FX_Div(FX32_CONST(9.8f), FX_Mul(FX_Mul(ball->vel.y, ball->vel.y), FX32_CONST(2.0f)));
    outPoints->x = ball->launchPos.x;
    outPoints->z = ball->launchPos.z;
    outPoints++;
    for (int i = 1; i < segments; i++) {
        fx32 dx = FX_Div(FX_Mul(ball->targetX - ball->launchPos.x, FX32_CONST(i)), FX32_CONST(segments));
        fx32 dz = FX_Div(FX_Mul(ball->targetZ - ball->launchPos.z, FX32_CONST(i)), FX32_CONST(segments));
        outPoints->x = ball->launchPos.x + dx;
        outPoints->z = ball->launchPos.z + dz;
        if (applyHeight) {
            fx32 dist = (cosAngle != 0) ? FX_Div(dx, cosAngle) : 0;
            fx32 height;
            if (slopeRatio == 0) {
                height = -FX_Mul(gravityCoeff, FX_Mul(dist, dist));
            } else {
                height = FX_Mul(dist, slopeRatio) - FX_Mul(gravityCoeff, FX_Mul(dist, dist));
            }
            outPoints->z -= height;
        }
        outPoints++;
    }
    outPoints->x = ball->targetX;
    outPoints->z = ball->targetZ;
    return TRUE;
}

BOOL CUtilGame::hasNoOpponentGoalkeeper(Unit *unit)
{
    return getPkGoalkeeper(GetOpponentTeamIdx(unit)) == NULL;
}
