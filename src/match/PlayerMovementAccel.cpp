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

fx32 CUtilGame::calcAcceleratedUnitSpeed(Unit *unit)
{
    return calcAcceleratedUnitSpeed(unit, calcUnitMaxMoveSpeed(unit, FALSE));
}

fx32 CUtilGame::calcAcceleratedUnitSpeed(Unit *unit, fx32 maxSpeed)
{
    SThinkActionData *actionData = getUnitThinkActionData(unit);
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
    } else if (speed < 0) {
        speed = 0;
    }
    return speed;
}
