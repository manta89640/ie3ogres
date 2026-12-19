// clang-format off
#include "CLogicThink.hpp"
#include "CThinkManager.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

int CLogicThink::benchUnit(Unit *unit, int posIdx)
{
    if (unit == NULL) {
        return 0;
    }
    int prevPos = unit->getPositionIdx(0);
    unit->removeStatusFlags(8);
    unit->setPositionIdx(posIdx, 0);
    if (unit->isGoalkeeper()) {
        clearUnitGoalkeeperFlag(unit);
    }
    rebuildRosterCache();
    return prevPos;
}

int CLogicThink::benchUnitByNo(u16 unitNo, u8 posIdx)
{
    return benchUnit(FindActiveUnitByNo(unitNo, 0), posIdx);
}

BOOL CLogicThink::deployUnitToField(Unit *unit, int posIdx, fx32 x, fx32 y)
{
    if (!IsFieldPositionIdx(posIdx)) {
        return FALSE;
    }
    if (unit == NULL) {
        return FALSE;
    }
    if (isGoalkeeperPosition(unit->getTeamIdx(), posIdx, 0)) {
        setUnitGoalkeeperFlag(unit);
    } else {
        clearUnitGoalkeeperFlag(unit);
    }
    unit->clearWaypoints();
    int ballZone = 0;
    if (gUtilGame != NULL) {
        ballZone = gUtilGame->getBallZoneIdx();
    }
    unit->addStatusFlags(8);
    unit->setPositionIdx(posIdx, 0);
    if (IsPosInFieldBounds(x, y) || ballZone == 5 || ballZone == 7) {
        if (unit->fieldPresence != NULL) {
            unit->fieldPresence->pos.x = x;
            unit->fieldPresence->pos.y = y;
        }
    } else {
        FieldPos homePos;
        if (gUtilGame != NULL) {
            gUtilGame->getUnitHomePosition(unit, &homePos, TRUE);
        }
        if (unit->fieldPresence != NULL) {
            unit->fieldPresence->pos.x = homePos.x;
            unit->fieldPresence->pos.y = homePos.z;
        }
    }
    return TRUE;
}

BOOL CLogicThink::deployUnitToFieldByNo(u16 unitNo, u8 posIdx, fx32 x, fx32 y)
{
    return deployUnitToField(FindActiveUnitByNo(unitNo, 0), posIdx, x, y);
}

BOOL CLogicThink::assignUnitPosition(Unit *unit, int posIdx, fx32 x, fx32 y)
{
    if (unit == NULL) {
        return FALSE;
    }
    unit->setPositionIdx(posIdx, 0);
    if (IsFieldPositionIdx(posIdx)) {
        deployUnitToField(unit, posIdx, x, y);
    } else {
        benchUnit(unit, posIdx);
    }
    return TRUE;
}

BOOL CLogicThink::swapTeamRosterSlots(int teamIdx, int posA, int posB)
{
    Unit *unitA = FindUnitByTeamAndPos(teamIdx, posA, 0);
    Unit *unitB = FindUnitByTeamAndPos(teamIdx, posB, 0);
    FieldPos posAField;
    FieldPos posBField;
    InvalidateFieldPos(&posAField);
    InvalidateFieldPos(&posBField);
    if (unitA != NULL && unitA->isOnField()) {
        SUnitFieldPresence *fp = unitA->fieldPresence;
        if (fp != NULL) {
            posAField.x = fp->pos.x;
            posAField.z = fp->pos.y;
        }
    }
    if (unitB != NULL && unitB->isOnField()) {
        SUnitFieldPresence *fp = unitB->fieldPresence;
        if (fp != NULL) {
            posBField.x = fp->pos.x;
            posBField.z = fp->pos.y;
        }
    }
    if (unitA == NULL && unitB == NULL) {
        return FALSE;
    }
    if (unitA != NULL) {
        assignUnitPosition(unitA, posB, posBField.x, posBField.z);
    }
    if (unitB != NULL) {
        assignUnitPosition(unitB, posA, posAField.x, posAField.z);
    }
    if (isWirelessBattleHost()) {
        getWirelessTeamRoster(teamIdx)->swapSlots(posA, posB);
    } else {
        STeamRoster *roster;
        if (isWirelessBattleClient()) {
            roster = getTeamRoster(2);
        } else {
            roster = getTeamRoster(teamIdx);
        }
        roster->swapSlots(posA, posB);
    }
    syncTeamRosterPositions(teamIdx);
    rebuildRosterCache();
    refreshAllGoalkeeperFlags();
    if (gUtilGame != NULL) {
        gUtilGame->updateFieldUnits(TRUE, FALSE);
    }
    return TRUE;
}

void CLogicThink::refreshAllGoalkeeperFlags(void)
{
    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit != NULL && unit->isOnField()) {
            int teamIdx = unit->getTeamIdx();
            if (isGoalkeeperPosition(teamIdx, unit->getPositionIdx(0), 0)) {
                setUnitGoalkeeperFlag(unit);
            } else {
                clearUnitGoalkeeperFlag(unit);
            }
        }
    }
}

BOOL CLogicThink::isTeamKeeperRequired(int sideIdx)
{
    if (this->battleRuleInfo.isSpecialRuleEnabled() && this->battleRuleInfo.isTeamKeeperRequired(sideIdx)) {
        return TRUE;
    }
    return FALSE;
}

void CLogicThink::setTeamFormationId(int teamIdx, u16 formationId, BOOL isMini, bool isWc, bool applyNow)
{
    st_team_info *info = getTeamInfo(teamIdx);
    u16 *dst;
    if (isMini) {
        dst = &info->tir.fmtMini;
    } else if (isWc) {
        dst = &info->fmtWc;
    } else {
        dst = &info->tir.fmtNormal;
    }
    if (gUtilGame != NULL) {
        bool changed;
        applyFormationData(formationId, gUtilGame->getTeamPitchSide(teamIdx), &changed);
        if (applyNow && changed) {
            gUtilGame->refreshTeamFormationSlots(teamIdx);
        }
    }
    *dst = formationId;
}

u16 CLogicThink::getTeamFormationId(int teamIdx, BOOL isMini, BOOL isWc)
{
    st_team_info *info = getTeamInfo(teamIdx);
    if (isMini) {
        return info->tir.fmtMini;
    }
    if (isWc) {
        return info->fmtWc;
    }
    return info->tir.fmtNormal;
}

fx32 CLogicThink::getFieldCenterX(void)
{
    return (gFieldEnvData.fieldBounds[0] + gFieldEnvData.fieldBounds[2]) >> 1;
}

fx32 CLogicThink::getFieldCenterY(void)
{
    return (gFieldEnvData.fieldBounds[1] + gFieldEnvData.fieldBounds[3]) >> 1;
}
