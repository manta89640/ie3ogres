// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "CUnitMan.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
// clang-format on

extern fx32 gMatchPhysicsConsts[];
extern FieldPos gBallTargetPos;

u16 CUtilGame::turnAngleWithSpeedCost(int curAngle, int targetAngle, fx32 *ioSpeed)
{
    int diff = targetAngle - curAngle;
    while (diff > 0x8000) {
        diff -= 0x10000;
    }
    while (diff < -0x8000) {
        diff += 0x10000;
    }

    int absDiff = (diff < 0) ? -diff : diff;
    int step = 0x18E3;
    while (absDiff >= step) {
        if (*ioSpeed < 0) {
            int rem = (diff > 0) ? (targetAngle - absDiff) : (targetAngle + absDiff);
            *ioSpeed = 0;
            return (u16)rem;
        }
        absDiff -= step;
        *ioSpeed -= gMatchPhysicsConsts[1];
    }

    if (*ioSpeed < 0) {
        *ioSpeed = 0;
    }
    return (u16)targetAngle;
}

fx32 CUtilGame::applyUnitTurnCost(Unit *unit, int targetAngle, fx32 speed)
{
    fx32 remSpeed = speed;
    unit->fieldPresence->angle = turnAngleWithSpeedCost(unit->fieldPresence->angle, (u16)targetAngle, &remSpeed);
    return speed - remSpeed;
}

void CUtilGame::setUnitMoveSpeed(Unit *unit, fx32 speed)
{
    SetUnitMoveSpeedWithLimit(unit, speed, calcUnitMaxMoveSpeed(unit, FALSE));
}

void SetUnitMoveSpeedWithLimit(Unit *unit, fx32 speed, fx32 maxSpeed)
{
    if (speed > maxSpeed) {
        speed = maxSpeed;
    } else if (speed < 0) {
        speed = 0;
    }
    unit->thinkState->moveSpeed = speed;
    unit->thinkState->displaySpeed = speed;
}

fx32 CUtilGame::updateUnitStrideSpeed(Unit *unit)
{
    SThinkActionData *actionData = getUnitThinkActionData(unit);
    int speedStat = getUnitEffectiveStat(8, unit);
    SUnitThinkState *thinkState = unit->thinkState;
    fx32 speed = FX_Mul(speedStat * actionData->walkSpeedScale, 0x19A);

    u8 phase = thinkState->stridePhase;
    int cadence = -1;
    switch (phase) {
    case 0:
        cadence = 4;
        break;
    case 1:
        cadence = 6;
        break;
    case 2:
        cadence = 6;
        break;
    case 3:
        cadence = 5;
        break;
    case 4:
        cadence = 4;
        break;
    case 5:
        cadence = 2;
        break;
    case 6:
        cadence = 1;
        break;
    case 7:
        cadence = 0;
        break;
    }

    if (cadence != -1) {
        speed = FX_Mul(speed, (cadence << 12) >> 2);
    }

    thinkState->stridePhase = (phase + 1) & 7;
    setUnitMoveSpeed(unit, speed);
    return speed;
}

#pragma opt_propagation off
BOOL CUtilGame::isUnitFacingNearBall(Unit *unit, u16 maxAngleDiff)
{
    fx32 *ballPos = (fx32 *)&gBall;
    if (hasBallTargetPos(&gBall)) {
        ballPos = (fx32 *)&gBallTargetPos;
    }
    fx32 ux = unit->fieldPresence->pos.x;
    fx32 uy = unit->fieldPresence->pos.y;
    u16 angle = FX_Atan2Idx(ballPos[1] - uy, ballPos[0] - ux);
    if (!IsAngleWithinRange(unit->fieldPresence->angle, angle, maxAngleDiff)) {
        return FALSE;
    }
    return calcFieldDistance(unit->fieldPresence, ballPos) < 0x30000;
}
#pragma opt_propagation reset
