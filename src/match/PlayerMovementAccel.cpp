// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "CUnitMan.hpp"
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
// clang-format on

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
