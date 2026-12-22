// clang-format off
#include "CUtilGame.hpp"
#include "CUnitMan.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "Random.hpp"
// clang-format on

BOOL CUtilGame::areUnitsFacingEachOther(int unitIdxA, int unitIdxB)
{
    Unit *unitA = GetUnit(unitIdxA);
    Unit *unitB = GetUnit(unitIdxB);
    if (unitA == NULL || unitB == NULL) {
        return FALSE;
    }
    int dirB = unitB->fieldPresence->direction;
    int dirA = unitA->fieldPresence->direction;
    if (dirA == (dirB + 4) % 8 || dirA == (dirB + 5) % 8 || dirA == (dirB + 3) % 8) {
        return TRUE;
    }
    return FALSE;
}

#pragma optimization_level 2
EncountRecord *CUtilGame::allocEncountRecord(void)
{
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        encountRecordIdx = 0;
        return encountRecords;
    }
    encountRecordIdx++;
    if (encountRecordIdx >= 16) {
        encountRecordIdx = 0;
    }
    EncountRecord *rec = &encountRecords[encountRecordIdx];
    MI_CpuFill8(rec, 0, sizeof(EncountRecord));
    for (int i = 0; i < 3; i++) {
        rec->attackerIds[i] = -1;
        rec->defenderIds[i] = -1;
    }
    return &encountRecords[encountRecordIdx];
}
#pragma optimization_level reset

EncountRecord *CUtilGame::getCurrentEncountRecord(void)
{
    int idx = encountRecordIdx;
    if (gGameData.isWirelessMatch && !gWirelessUtil.isHost) {
        return encountRecords;
    }
    if (isEventPlaying()) {
        idx = (s8)getCurrentMatchStatePacket()[2];
    }
    if (idx < 0) {
        return NULL;
    }
    return &encountRecords[idx];
}

int CUtilGame::getActiveEncountAttackerIdx(void)
{
    s8 idx = (s8)getCurrentMatchStatePacket()[2];
    if (idx < 0) {
        return -1;
    }
    if (encountRecords[idx].isFinished()) {
        return -1;
    }
    return encountRecords[idx].attackerIds[0];
}

int CUtilGame::getActiveEncountDefenderIdx(void)
{
    s8 idx = (s8)getCurrentMatchStatePacket()[2];
    if (idx < 0) {
        return -1;
    }
    if (encountRecords[idx].isFinished()) {
        return -1;
    }
    return encountRecords[idx].defenderIds[0];
}

void CUtilGame::createForcedEncountResult(s8 attackerIdx, s8 defenderIdx, u8 resultType)
{
    EncountRecord *rec = allocEncountRecord();
    rec->attackerFlag = 1;
    rec->defenderFlag = 1;
    rec->attackerIds[0] = attackerIdx;
    rec->defenderIds[0] = defenderIdx;
    rec->setRandomResultPowers(resultType);
    rec->encountFlags |= 0x80;
}

BOOL CUtilGame::rollDummyEncountCheck(SCommandInfo *cmdInfo)
{
    (void)cmdInfo;
    Random::RandA(100);
    return TRUE;
}

void EncountRecord::setRandomResultPowers(int result)
{
    int powerA = Random::RandA(99) + 1;
    int powerB = Random::RandA(99) + 1;
    if (powerA < powerB) {
        int tmp = powerA;
        powerA = powerB;
        powerB = tmp;
    } else if (powerA == powerB) {
        if (powerB > 1) {
            powerB--;
        } else {
            powerA++;
        }
    }

    resultType = (u8)result;
    switch (resultType) {
    case 1:
    case 4:
        SetEncountAttackerPower(this, powerA);
        SetEncountDefenderPower(this, powerB);
        break;
    case 2:
    case 3:
        SetEncountAttackerPower(this, powerB);
        SetEncountDefenderPower(this, powerA);
        break;
    case 0:
    default:
        SetEncountAttackerPower(this, 1);
        SetEncountDefenderPower(this, 1);
        break;
    }
}

int EncountRecord::getAttackerIdx(void)
{
    if (matchesResultSide(1)) {
        return attackerIds[0];
    }
    if (matchesResultSide(2)) {
        return defenderIds[0];
    }
    return -1;
}

int EncountRecord::getDefenderIdx(void)
{
    if (matchesResultSide(1)) {
        return defenderIds[0];
    }
    if (matchesResultSide(2)) {
        return attackerIds[0];
    }
    return -1;
}

int EncountRecord::getAttackerPower(void)
{
    return (((powerHiBits & 0xC0) >> 6) << 8) | attackerPowerLo;
}

int EncountRecord::getDefenderPower(void)
{
    return (((powerHiBits & 0x30) >> 4) << 8) | defenderPowerLo;
}

void SetEncountAttackerPower(void *record, int power)
{
    EncountRecord *rec = (EncountRecord *)record;
    if (power < 1) {
        power = 1;
    }
    if (power > 999) {
        power = 999;
    }
    rec->powerHiBits = (((power & 0x300) >> 8) << 6) | (rec->powerHiBits & 0x3F);
    rec->attackerPowerLo = (u8)power;
}

void SetEncountDefenderPower(void *record, int power)
{
    EncountRecord *rec = (EncountRecord *)record;
    if (power < 1) {
        power = 1;
    }
    if (power > 999) {
        power = 999;
    }
    rec->powerHiBits = (((power & 0x300) >> 8) << 4) | (rec->powerHiBits & 0xCF);
    rec->defenderPowerLo = (u8)power;
}

BOOL EncountRecord::matchesResultSide(int side)
{
    switch (side) {
    case 1:
    case 3:
        return (resultType == 1 || resultType == 3);
    case 2:
    case 4:
        return (resultType == 2 || resultType == 4);
    case 0:
        return (resultType == 0);
    default:
        return FALSE;
    }
}
