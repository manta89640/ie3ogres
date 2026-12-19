// clang-format off
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
// clang-format on

void BallState::setStateFlagBit(u8 mask, BOOL enable)
{
    if (enable) {
        stateFlags |= mask;
    } else {
        stateFlags &= (u8)~mask;
    }
}

void BallState::setShootFlagBit(u8 mask, BOOL enable)
{
    if (enable) {
        shootFlag |= mask;
    } else {
        shootFlag &= (u8)~mask;
    }
}

void BallState::setBallFlag10(BOOL enable)
{
    setStateFlagBit(0x10, enable);
}

void BallState::setBallStopped(BOOL stopped)
{
    setStateFlagBit(0x01, stopped);
}

void BallState::setBallState(int state)
{
    setStateFlagBit(0x02, state);
}

void BallState::setBallArcHidden(BOOL enable)
{
    setStateFlagBit(0x40, enable);
}

void BallState::setBallLocked(BOOL locked)
{
    setStateFlagBit(0x04, locked);
}

void BallState::setBallFlag80(BOOL enable)
{
    setStateFlagBit(0x80, enable);
}

void BallState::setShootFlag01(BOOL enable)
{
    setShootFlagBit(0x01, enable);
}

void BallState::setShootFlag02(BOOL enable)
{
    setShootFlagBit(0x02, enable);
}

void BallState::setShootFlag04(BOOL enable)
{
    setShootFlagBit(0x04, enable);
}

void BallState::setShootFlag08(BOOL enable)
{
    setShootFlagBit(0x08, enable);
}

void BallState::setShootFlag40(BOOL enable)
{
    setShootFlagBit(0x40, enable);
}

BOOL BallState::isSameTeamAsLastOwner(int unitIdx)
{
    Unit *unit = GetUnit(unitIdx);
    Unit *lastOwner = GetUnit(lastOwnerUnitIdx);
    if (unit == NULL || lastOwner == NULL) {
        return FALSE;
    }
    return IsSameTeam(lastOwnerUnitIdx, unitIdx);
}

void BallState::setNoArcFlag(u8 flag)
{
    noArcFlag = flag;
    if (flag == 0) {
        setBallArcHidden(TRUE);
    } else {
        setBallArcHidden(FALSE);
    }
}

void BallState::loadSyncState(SBallSyncState *sync)
{
    pos.x = sync->pos.x;
    pos.y = sync->pos.y;
    pos.z = sync->pos.z;
    targetX = sync->targetX;
    targetZ = sync->targetZ;
    flightHeight = sync->flightHeight;
    vel.y = sync->velY;
    ownerUnitIdx = (s8)sync->ownerUnitIdx;
    lastOwnerUnitIdx = (s8)sync->lastOwnerUnitIdx;
    moveAngle = sync->moveAngle;
    syncParam = sync->syncParam;
    inFlight = sync->inFlight;
    groundFlag = sync->groundFlag;
    bounceFlag = sync->bounceFlag;
    flightPad = sync->flightPad;
    noArcFlag = sync->noArcFlag;
    stateFlags = sync->stateFlags;
}

int BallState::getCurrentOrLastOwnerIdx(void)
{
    int idx = ownerUnitIdx;
    if (idx < 0) {
        idx = lastOwnerUnitIdx;
    }
    return idx;
}
