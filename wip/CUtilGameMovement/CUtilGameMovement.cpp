// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

extern fx32 gMatchPhysicsConsts[];
BOOL IsAngleWithinTolerance(u16 angleA, u16 angleB, u16 maxDiff);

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
    fx32 maxSpeed = calcUnitMaxMoveSpeed(unit, FALSE);
    if (speed > maxSpeed) {
        speed = maxSpeed;
    } else if (speed < 0) {
        speed = 0;
    }
    unit->thinkState->moveSpeed = speed;
    unit->thinkState->cachedMoveSpeed = speed;
}

fx32 CUtilGame::updateUnitStrideSpeed(Unit *unit)
{
    SThinkActionData *actionData = getUnitThinkActionData(unit);
    int speedStat = getUnitEffectiveStat(8, unit);
    SUnitThinkState *thinkState = unit->thinkState;
    fx32 speed = FX_Mul(speedStat * actionData->actionHeader[0x0E], 0x19A);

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

BOOL CUtilGame::isUnitFacingNearBall(Unit *unit, u16 maxAngleDiff)
{
    SBallGroundPos *ballPos = &gBall.groundPos;
    if (hasBallTargetPos(&gBall)) {
        ballPos = &gBall.targetPos;
    }

    SUnitFieldPresence *fp = unit->fieldPresence;
    fx32 dx = ballPos->x - fp->pos.x;
    fx32 dy = ballPos->y - fp->pos.y;
    u16 angle = FX_Atan2Idx(dy, dx);
    if (!IsAngleWithinTolerance(unit->fieldPresence->angle, angle, maxAngleDiff)) {
        return FALSE;
    }

    if (calcFieldDistance(unit->fieldPresence, ballPos) < 0x30000) {
        return TRUE;
    }
    return FALSE;
}

fx32 CUtilGame::calcUnitAccelStep(fx32 maxSpeed)
{
    return FX_Mul(maxSpeed, 0x266);
}

#pragma opt_propagation off
fx32 CUtilGame::calcAcceleratedUnitSpeed(Unit *unit)
{
    SThinkActionData *actionData = getUnitThinkActionData(unit);
    fx32 maxSpeed;
    fx32 minSpeed = 0;
    maxSpeed = calcUnitMaxMoveSpeed(unit, minSpeed);
    fx32 speed = unit->thinkState->moveSpeed;

    if (speed < maxSpeed) {
        if ((isBallChaseAction(actionData) || unit->isFieldFlag20()) &&
            isUnitFacingNearBall(unit, 0x4000) &&
            gBall.lastOwnerUnitIdx >= 0 &&
            gBall.lastOwnerUnitIdx != unit->companionIdx &&
            IsSameTeam(gBall.lastOwnerUnitIdx, unit->companionIdx) &&
            gBall.ownerUnitIdx < 0) {
            if (speed != maxSpeed) {
                speed = maxSpeed;
            }
        } else if (actionData->flags & 0x200) {
            speed = maxSpeed;
        } else if (actionData->flags & 0x100) {
            speed = maxSpeed;
        } else {
            speed += calcUnitAccelStep(maxSpeed);
        }
    }

    if (speed > maxSpeed) {
        speed = maxSpeed;
    } else if (speed < minSpeed) {
        speed = minSpeed;
    }
    return speed;
}
#pragma opt_propagation reset
