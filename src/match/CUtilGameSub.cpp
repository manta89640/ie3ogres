// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include <string.h>
// clang-format on

BOOL CUtilGame::addSubstitutionPair(Unit *outUnit, Unit *inUnit)
{
    if (outUnit == NULL || inUnit == NULL) {
        return FALSE;
    }
    if (outUnit->getTeamIdx() != inUnit->getTeamIdx()) {
        return FALSE;
    }
    if (subPairCount >= 5) {
        return FALSE;
    }
    subOutUnits[subPairCount] = outUnit;
    subInUnits[subPairCount] = inUnit;
    subPairCount++;
    return TRUE;
}

void CUtilGame::clearSubstitutionQueue(void)
{
    for (int i = 0; i < 5; i++) {
        subOutUnits[i] = NULL;
        subInUnits[i] = NULL;
    }
    subPairCount = 0;
    subQueueFlag = 0;
    subTeamIdx = -1;
    MI_CpuFill8(savedTeamRoster, 0, sizeof(savedTeamRoster));
}

BOOL CUtilGame::hasPendingSubstitutions(void)
{
    return subPairCount > 0;
}

int CUtilGame::getPendingSubstitutionCount(void)
{
    return subPairCount;
}

Unit *CUtilGame::getSubstitutionUnit(int idx, BOOL isIncoming)
{
    if (idx < 0 || idx >= subPairCount) {
        return NULL;
    }
    if (isIncoming) {
        return subInUnits[idx];
    }
    return subOutUnits[idx];
}

int CUtilGame::getSubstitutionTeamIdx(void)
{
    if (subPairCount > 5 || subPairCount <= 0) {
        return -1;
    }
    return subOutUnits[0]->getTeamIdx();
}

BOOL CUtilGame::saveTeamRosterSnapshot(int teamIdx)
{
    STeamRoster *roster = gLogicThink.getTeamRoster(teamIdx);
    if (roster == NULL) {
        return FALSE;
    }
    MI_CpuCopy8(roster, savedTeamRoster, sizeof(savedTeamRoster));
    subTeamIdx = teamIdx;
    return TRUE;
}

BOOL CUtilGame::hasTeamRosterChanged(void)
{
    STeamRoster *roster = gLogicThink.getTeamRoster(subTeamIdx);
    if (roster != NULL) {
        return memcmp(savedTeamRoster, roster, 22) != 0;
    }
    return FALSE;
}

BOOL CUtilGame::buildSubstitutionQueueFromDiff(void)
{
    if (hasPendingSubstitutions()) {
        return FALSE;
    }
    if (subTeamIdx == -1) {
        return FALSE;
    }
    STeamRoster *saved = (STeamRoster *)savedTeamRoster;
    STeamRoster *current = gLogicThink.getTeamRoster(subTeamIdx);
    if (saved == NULL || current == NULL) {
        return FALSE;
    }

    int benchChanged[5];
    int fieldChanged[11];
    int benchCount = 0;
    int fieldCount = 0;

    for (int i = 11; i < 16; i++) {
        int j;
        for (j = 11; j < 16; j++) {
            if (current->getUnitNo(i) == saved->getUnitNo(j)) {
                break;
            }
        }
        if (j == 16) {
            benchChanged[benchCount++] = i;
        }
    }

    for (int i = 0; i < 11; i++) {
        int j;
        for (j = 0; j < 11; j++) {
            if (current->getUnitNo(i) == saved->getUnitNo(j)) {
                break;
            }
        }
        if (j == 11) {
            fieldChanged[fieldCount++] = i;
        }
    }

    if (benchCount == 0 && fieldCount == 0) {
        return FALSE;
    }

    for (int i = 0; i < benchCount; i++) {
        Unit *outUnit = FindActiveUnitByNo(current->getUnitNo(benchChanged[i]), FALSE);
        Unit *inUnit = FindActiveUnitByNo(current->getUnitNo(fieldChanged[i]), FALSE);
        if (outUnit != NULL && inUnit != NULL) {
            if (!addSubstitutionPair(outUnit, inUnit)) {
                break;
            }
        }
    }
    return TRUE;
}
