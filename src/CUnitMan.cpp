// clang-format off
#include "CUnitMan.hpp"
#include "LinkShooter.hpp"
#include "CAllocator.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "init/arm9_init.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN8CUnitMan7hasUnitEti(void);
void _ZN8CUnitMan15removeCompanionEs(void);
void _ZN8CUnitMan13allocUnitSlotEv(void);
void _Z13UnitSaveClearP12st_unit_save(void);
void _ZN8CUnitMan15getManagerFlagsEv(void);
void _ZN8CUnitMan19assignFieldPresenceEP4Unit(void);
void _ZN8CUnitMan16assignThinkStateEP4Unit(void);
void _ZN8CUnitMan14assignSaveSlotEP4Unit(void);
void _ZN4Unit14setStatusFlagsEt(void);
void _ZN4Unit14addStatusFlagsEt(void);
void _ZN11CLogicThink11getUnitBaseEtP12st_unit_base(void);
void _ZN4Unit11getSaveDataEv(void);
void _Z12UnitSaveCopyP12st_unit_savePKS_(void);
void _Z18UnitSaveSetTeamIdxP12st_unit_savei(void);
void _Z17UnitSaveSetUnitNoP12st_unit_savet(void);
void _Z19UnitSaveSetSchoolNoP12st_unit_saveh(void);
void _ZN11CLogicThink11getTeamInfoEi(void);
void _Z17UnitSaveSetWearNoP12st_unit_savet(void);
void _ZN4Unit12setEnemyFlagEi(void);
void _ZN4Unit12getRawUnitIdEv(void);
void _ZN4Unit10isAwaySideEv(void);
void _Z17UnitSaveSetItemIdP12st_unit_saveit(void);
void _ZN11CLogicThink17equipUnitItemByNoEttii(void);
void _ZN11CLogicThink12setUnitLevelEP4Unitii(void);
void _ZN4Unit8fullHealEv(void);
void _ZN11CLogicThink15getUnitStatDataEtP13SUnitStatData(void);
void _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData(void);
void _ZN9CUtilGame14isEventPlayingEv(void);
void _ZN4Unit13findSpCmdSlotEt(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN4Unit15willSpCmdEvolveEthh(void);
void _ZN4Unit13setFieldStateEht(void);
void _Z19UnitSaveSetSpCmdCntP12st_unit_saveih(void);
}
#endif

CUnitMan::CUnitMan()
{
    units = NULL;
    companions = NULL;
    savesStart = NULL;
    savesEnd = NULL;
    unitCount = 0;
    crcs = NULL;
    fieldPresence = NULL;
    thinkStates = NULL;
    managerFlags = 0;
}

CUnitMan::~CUnitMan()
{
    finalize();
}

BOOL CUnitMan::init(u16 count)
{
    if (companions != NULL || units != NULL || savesStart != NULL) {
        return FALSE;
    }

    units = (Unit *)gAllocator.allocate(count * sizeof(Unit));
    if (units == NULL) {
        return FALSE;
    }
    MI_CpuFill8(units, 0, count * sizeof(Unit));

    companions = (Unit **)gAllocator.allocate(count * sizeof(Unit *));
    if (companions == NULL) {
        return FALSE;
    }
    MI_CpuFill8(companions, 0, count * sizeof(Unit *));

    savesStart = (st_unit_save *)gAllocator.allocate(count * sizeof(st_unit_save));
    if (savesStart == NULL) {
        return FALSE;
    }
    MI_CpuFill8(savesStart, 0, count * sizeof(st_unit_save));

    crcs = (u32 *)gAllocator.allocate(count * sizeof(u32) + 0x1A);
    if (crcs == NULL) {
        return FALSE;
    }
    MI_CpuFill8(crcs, 0, count * sizeof(u32) + 0x1A);

    unitCount = count;
    savesEnd = &savesStart[count - 1];
    gLogicThink.updateUnitSaveCrc(NULL);
    return TRUE;
}

void CUnitMan::finalize(void)
{
    if (units != NULL) {
        gAllocator.deallocate(units);
        units = NULL;
    }
    if (companions != NULL) {
        gAllocator.deallocate(companions);
        companions = NULL;
    }
    if (savesStart != NULL) {
        gAllocator.deallocate(savesStart);
        savesStart = NULL;
    }
    if (crcs != NULL) {
        gAllocator.deallocate(crcs);
        crcs = NULL;
    }
    fieldPresence = NULL;
    thinkStates = NULL;
    savesEnd = NULL;
    unitCount = 0;
    managerFlags = 0;
}

u16 CUnitMan::getUnitCount(void)
{
    return unitCount;
}

#ifdef NONMATCHING
Unit *CUnitMan::addUnit(s16 slotIdx, int teamIdx, u16 unitNo, int level)
{
    Unit *unit = NULL;

    if (gGameData.isWirelessMatch == 0) {
        if (hasUnit(unitNo, teamIdx)) {
            return unit;
        }
    }

    removeCompanion(slotIdx);
    unit = allocUnitSlot();
    if (unit != NULL) {
        companions[slotIdx] = unit;
        MI_CpuFill8(unit, 0, sizeof(Unit));
        st_unit_save tempSave;
        UnitSaveClear(&tempSave);
        unit->companionIdx = slotIdx;

        if (getManagerFlags() & 1) {
            assignFieldPresence(unit);
        }
        if (getManagerFlags() & 2) {
            assignThinkState(unit);
        }
        assignSaveSlot(unit);
        unit->setStatusFlags(1);
        if (teamIdx == 0) {
            unit->addStatusFlags(0x20);
        } else {
            unit->addStatusFlags(0x40);
        }

        if (unitNo != 0) {
            if (!gLogicThink.getUnitBase(unitNo, &unit->base)) {
                return unit;
            }
            st_unit_save *origSave = unit->getSaveData();
            UnitSaveCopy(&tempSave, origSave);
            unit->save = &tempSave;
            UnitSaveClear(&tempSave);
            UnitSaveSetTeamIdx(&tempSave, (u8)teamIdx);
            UnitSaveSetUnitNo(&tempSave, unitNo);
            UnitSaveSetSchoolNo(&tempSave, unit->base.schoolNo);

            if (gLogicThink.getTeamInfo(teamIdx) != NULL) {
                UnitSaveSetWearNo(&tempSave, unit->base.defaultWearNo);
            }

            unit->setEnemyFlag(teamIdx);
            u16 rawId = unit->getRawUnitId();
            st_team_info *teamInfo = gLogicThink.getTeamInfo(teamIdx);
            if (teamInfo != NULL && teamInfo->tir.defaultShoes != 0) {
                if (unit->isAwaySide()) {
                    UnitSaveSetItemId(&tempSave, 0, teamInfo->tir.defaultShoes);
                } else {
                    gLogicThink.equipUnitItemByNo(rawId, teamInfo->tir.defaultShoes, 0, FALSE);
                }
            }

            gLogicThink.setUnitLevel(unit, level, FALSE);
            unit->fullHeal();

            SUnitStatData statData;
            if (gLogicThink.getUnitStatData(rawId, &statData)) {
                gLogicThink.applyUnitStatData((u16)slotIdx, &statData);
            }

            unit->save = origSave;
            UnitSaveCopy(unit->getSaveData(), &tempSave);
        }
    }
    return unit;
}
#else
asm Unit *CUnitMan::addUnit(s16 slotIdx, int teamIdx, u16 unitNo, int level)
{
    stmfd sp!, {r4, r5, r6, r7, r8, r9, r10, lr}
    sub sp, sp, #0xb8
    ldr r4, =gGameData
    mov r5, r0
    ldrb r4, [r4, #0x1a]
    mov r8, r1
    mov r9, r2
    mov r7, r3
    cmp r4, #0
    mov r4, #0
    bne _skipHasUnit
    mov r1, r7
    bl _ZN8CUnitMan7hasUnitEti
    cmp r0, #0
    addne sp, sp, #0xb8
    movne r0, r4
    ldmnefd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
_skipHasUnit:
    mov r0, r5
    mov r1, r8
    bl _ZN8CUnitMan15removeCompanionEs
    mov r0, r5
    bl _ZN8CUnitMan13allocUnitSlotEv
    movs r4, r0
    beq _done
    ldr r3, [r5, #8]
    mov r1, #0
    mov r2, #0x98
    str r4, [r3, r8, lsl #2]
    bl MI_CpuFill8
    add r0, sp, #0x4c
    bl _Z13UnitSaveClearP12st_unit_save
    mov r0, r5
    strh r8, [r4, #0x94]
    bl _ZN8CUnitMan15getManagerFlagsEv
    tst r0, #1
    beq _skipField
    mov r0, r5
    mov r1, r4
    bl _ZN8CUnitMan19assignFieldPresenceEP4Unit
_skipField:
    mov r0, r5
    bl _ZN8CUnitMan15getManagerFlagsEv
    tst r0, #2
    beq _skipThink
    mov r0, r5
    mov r1, r4
    bl _ZN8CUnitMan16assignThinkStateEP4Unit
_skipThink:
    mov r0, r5
    mov r1, r4
    bl _ZN8CUnitMan14assignSaveSlotEP4Unit
    mov r0, r4
    mov r1, #1
    bl _ZN4Unit14setStatusFlagsEt
    cmp r9, #0
    mov r0, r4
    bne _awayFlag
    mov r1, #0x20
    b _setSideFlag
_awayFlag:
    mov r1, #0x40
_setSideFlag:
    bl _ZN4Unit14addStatusFlagsEt
    cmp r7, #0
    beq _done
    ldr r10, =gLogicThink
    mov r1, r7
    mov r0, r10
    mov r2, r4
    bl _ZN11CLogicThink11getUnitBaseEtP12st_unit_base
    cmp r0, #0
    addeq sp, sp, #0xb8
    mov r0, r4
    ldmeqfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
    bl _ZN4Unit11getSaveDataEv
    mov r6, r0
    add r5, sp, #0x4c
    mov r1, r6
    mov r0, r5
    bl _Z12UnitSaveCopyP12st_unit_savePKS_
    mov r0, r5
    str r5, [r4, #0x68]
    bl _Z13UnitSaveClearP12st_unit_save
    mov r0, r5
    mov r1, r9
    bl _Z18UnitSaveSetTeamIdxP12st_unit_savei
    mov r1, r7
    mov r0, r5
    bl _Z17UnitSaveSetUnitNoP12st_unit_savet
    ldrb r1, [r4, #0x4d]
    mov r0, r5
    bl _Z19UnitSaveSetSchoolNoP12st_unit_saveh
    mov r0, r10
    mov r1, r9
    bl _ZN11CLogicThink11getTeamInfoEi
    cmp r0, #0
    beq _skipWear
    ldrh r1, [r4, #0x58]
    mov r0, r5
    bl _Z17UnitSaveSetWearNoP12st_unit_savet
_skipWear:
    mov r0, r4
    mov r1, r9
    bl _ZN4Unit12setEnemyFlagEi
    mov r0, r4
    bl _ZN4Unit12getRawUnitIdEv
    ldr r10, =gLogicThink
    mov r7, r0
    mov r0, r10
    mov r1, r9
    bl _ZN11CLogicThink11getTeamInfoEi
    movs r9, r0
    ldrneh r0, [r9, #0x30]
    cmpne r0, #0
    beq _skipShoes
    mov r0, r4
    bl _ZN4Unit10isAwaySideEv
    cmp r0, #0
    beq _homeShoes
    ldrh r2, [r9, #0x30]
    mov r0, r5
    mov r1, #0
    bl _Z17UnitSaveSetItemIdP12st_unit_saveit
    b _skipShoes
_homeShoes:
    mov r3, #0
    str r3, [sp]
    ldrh r2, [r9, #0x30]
    mov r0, r10
    mov r1, r7
    bl _ZN11CLogicThink17equipUnitItemByNoEttii
_skipShoes:
    ldr r10, =gLogicThink
    ldr r2, [sp, #0xd8]
    mov r0, r10
    mov r1, r4
    mov r3, #0
    bl _ZN11CLogicThink12setUnitLevelEP4Unitii
    mov r0, r4
    bl _ZN4Unit8fullHealEv
    add r9, sp, #4
    mov r0, r10
    mov r1, r7
    mov r2, r9
    bl _ZN11CLogicThink15getUnitStatDataEtP13SUnitStatData
    cmp r0, #0
    beq _restoreSave
    mov r1, r8, lsl #0x10
    mov r0, r10
    mov r2, r9
    mov r1, r1, lsr #0x10
    bl _ZN11CLogicThink17applyUnitStatDataEtP13SUnitStatData
_restoreSave:
    mov r0, r4
    str r6, [r4, #0x68]
    bl _ZN4Unit11getSaveDataEv
    mov r1, r5
    bl _Z12UnitSaveCopyP12st_unit_savePKS_
_done:
    mov r0, r4
    add sp, sp, #0xb8
    ldmfd sp!, {r4, r5, r6, r7, r8, r9, r10, pc}
}
#endif

Unit *CUnitMan::copyUnit(s16 slotIdx, Unit *srcUnit)
{
    Unit *dstUnit = addUnit(slotIdx, 0, 0, 0);
    if (dstUnit != NULL) {
        st_unit_save *dstSave = dstUnit->getSaveData();
        MI_CpuCopyFast(srcUnit, dstUnit, sizeof(Unit));
        dstUnit->save = dstSave;
        UnitSaveCopy(dstUnit->getSaveData(), srcUnit->getSaveData());
        dstUnit->companionIdx = slotIdx;
    }
    return dstUnit;
}

void CUnitMan::removeCompanion(s16 companionIdx)
{
    Unit *unit = getUnit(companionIdx);
    if (unit == NULL) {
        return;
    }
    releaseSaveSlot(unit);
    releaseFieldPresence(unit);
    releaseThinkState(unit);
    unit->statusFlags = 0;
    unit->companionIdx = 0;
    companions[companionIdx] = NULL;
}

#ifdef NONMATCHING
void CUnitMan::clearAllUnits(void)
{
    for (int i = 0; i < unitCount; i++) {
        removeCompanion(i);
    }
}
#else
asm void CUnitMan::clearAllUnits(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    mov r5, r0
    ldrh r0, [r5, #0x18]
    mov r4, #0
    cmp r0, #0
    ldmlefd sp!, {r3, r4, r5, pc}
_loop:
    mov r0, r5
    mov r1, r4
    bl _ZN8CUnitMan15removeCompanionEs
    ldrh r0, [r5, #0x18]
    add r4, r4, #1
    cmp r4, r0
    blt _loop
    ldmfd sp!, {r3, r4, r5, pc}
}
#endif

void CUnitMan::swapUnits(s16 slotA, s16 slotB)
{
    Unit *tmp = companions[slotA];
    if (slotA == slotB) {
        return;
    }
    companions[slotA] = companions[slotB];
    companions[slotB] = tmp;
    if (companions[slotA] != NULL) {
        companions[slotA]->companionIdx = slotA;
    }
    if (companions[slotB] != NULL) {
        companions[slotB]->companionIdx = slotB;
    }
}

void CUnitMan::moveUnit(s16 srcSlot, s16 dstSlot)
{
    removeCompanion(dstSlot);
    Unit *tmp = companions[dstSlot];
    companions[dstSlot] = companions[srcSlot];
    companions[srcSlot] = tmp;
    removeCompanion(srcSlot);
    if (companions[dstSlot] != NULL) {
        companions[dstSlot]->companionIdx = dstSlot;
    }
}

Unit *CUnitMan::getUnit(int slotIdx)
{
    if (slotIdx < 0 || unitCount <= slotIdx) {
        return NULL;
    }
    return companions[slotIdx];
}

Unit *CUnitMan::findUnitByNo(u16 unitNo)
{
    for (u16 i = 0; i < unitCount; i++) {
        Unit *unit = companions[i];
        if (unit != NULL && unit->base.unitNo == unitNo && unit->isActive()) {
            return unit;
        }
    }
    return NULL;
}

s16 CUnitMan::findEmptySlot(void)
{
    for (s16 i = 0; i < unitCount; i++) {
        if (getUnit((u16)i) == NULL) {
            return i;
        }
    }
    return -1;
}

BOOL CUnitMan::hasUnit(u16 unitNo, int teamIdx)
{
    if (teamIdx == 1 && gGameData.isMultiPlayer == 0) {
        unitNo |= 0x8000;
    }
    BOOL found = (findUnitByNo(unitNo) != NULL);
    return found != FALSE;
}

st_unit_save *CUnitMan::getSavesStart(void)
{
    return savesStart;
}

BOOL CUnitMan::isManagedSave(st_unit_save *save)
{
    if (save == NULL || savesStart == NULL || savesEnd == NULL) {
        return FALSE;
    }
    if (getSavesStart() > save || savesEnd < save) {
        return FALSE;
    }
    return TRUE;
}

void CUnitMan::setCrc(int idx, u32 crc)
{
    crcs[idx] = crc;
}

u32 CUnitMan::getCrc(int idx)
{
    return crcs[idx];
}

u32 *CUnitMan::getCrcs(void)
{
    return crcs;
}

void CUnitMan::attachThinkStates(SUnitThinkState *states)
{
    thinkStates = states;
    addManagerFlags(2);
    for (int i = 0; i < UNIT_PARTY_NUMBER; i++) {
        Unit *unit = getUnit(i);
        if (unit != NULL && unit->thinkState == NULL) {
            assignThinkState(unit);
        }
    }
}

void CUnitMan::detachThinkStates(void)
{
    for (int i = 0; i < unitCount; i++) {
        Unit *unit = getUnit(i);
        if (unit != NULL && unit->thinkState != NULL) {
            releaseThinkState(unit);
        }
    }
    thinkStates = NULL;
    removeManagerFlags(2);
}

void CUnitMan::attachFieldPresences(SUnitFieldPresence *presences)
{
    fieldPresence = presences;
    addManagerFlags(1);
    for (int i = 0; i < unitCount; i++) {
        Unit *unit = getUnit(i);
        if (unit != NULL && unit->fieldPresence == NULL) {
            assignFieldPresence(unit);
        }
    }
}

void CUnitMan::detachFieldPresences(void)
{
    for (int i = 0; i < unitCount; i++) {
        Unit *unit = getUnit(i);
        if (unit != NULL && unit->fieldPresence != NULL) {
            releaseFieldPresence(unit);
        }
    }
    fieldPresence = NULL;
    removeManagerFlags(2);
}

u16 CUnitMan::getManagerFlags(void)
{
    return managerFlags;
}

void CUnitMan::removeManagerFlags(u16 flags)
{
    managerFlags &= (u16)~flags;
}

void CUnitMan::addManagerFlags(u16 flags)
{
    managerFlags |= flags;
}

Unit *CUnitMan::allocUnitSlot(void)
{
    for (int i = 0; i < unitCount; i++) {
        if (!units[i].isActive()) {
            return &units[i];
        }
    }
    return NULL;
}

void CUnitMan::assignSaveSlot(Unit *unit)
{
    if (unit == NULL || !unit->hasNoSaveData() || savesStart == NULL) {
        return;
    }
    u32 idx = ((u32)unit - (u32)units) / sizeof(Unit);
    unit->save = &savesStart[idx];
    UnitSaveClear(unit->getSaveData());
}

void CUnitMan::releaseSaveSlot(Unit *unit)
{
    if (unit == NULL || unit->hasNoSaveData()) {
        return;
    }
    unit->save = NULL;
}

void CUnitMan::assignThinkState(Unit *unit)
{
    if (unit == NULL || unit->thinkState != NULL || thinkStates == NULL) {
        return;
    }
    u32 idx = ((u32)unit - (u32)units) / sizeof(Unit);
    unit->thinkState = &thinkStates[idx];
    unit->thinkState->init(TRUE);
}

void CUnitMan::releaseThinkState(Unit *unit)
{
    if (unit == NULL || unit->thinkState == NULL) {
        return;
    }
    unit->thinkState = NULL;
}

void CUnitMan::assignFieldPresence(Unit *unit)
{
    if (unit == NULL || unit->fieldPresence != NULL || fieldPresence == NULL) {
        return;
    }
    u32 idx = ((u32)unit - (u32)units) / sizeof(Unit);
    unit->fieldPresence = &fieldPresence[idx];
    MI_CpuFill8(unit->fieldPresence, 0, sizeof(SUnitFieldPresence));
}

void CUnitMan::releaseFieldPresence(Unit *unit)
{
    if (unit == NULL || unit->fieldPresence == NULL) {
        return;
    }
    unit->fieldPresence = NULL;
}

u16 Unit::getRawUnitId(void)
{
    return base.unitNo;
}

u16 Unit::getUnitId(void)
{
    return base.unitNo & 0x0FFF;
}

void Unit::setEnemyFlag(BOOL isEnemy)
{
    base.unitNo = (u16)((base.unitNo & ~0x8000) | ((isEnemy & 1) << 15));
}

u8 Unit::getLevel(void)
{
    return getSaveData()->lv;
}

void Unit::setCurrentTp(s16 tp)
{
    if (tp > getMaxTp()) {
        tp = getMaxTp();
    }
    if (tp < 0) {
        tp = 0;
    }
    UnitSaveSetTpCurrent(getSaveData(), tp);
}

s16 Unit::getCurrentTp(void)
{
    return getSaveData()->tp_current_;
}

s16 Unit::getMaxTp(void)
{
    return (s16)stats.tp_max;
}

void Unit::setCurrentSt(s16 st)
{
    if (st > getMaxSt()) {
        st = getMaxSt();
    }
    if (st < 0) {
        st = 0;
    }
    UnitSaveSetStCurrent(getSaveData(), st);
}

s16 Unit::getCurrentSt(void)
{
    return getSaveData()->st_current_;
}

s16 Unit::getMaxSt(void)
{
    return (s16)stats.st_max;
}

u8 Unit::getStat(int statIdx)
{
    return stats.stats[statIdx];
}

u8 Unit::getDefense(void)
{
    return getStat(3);
}

u8 Unit::getDribble(void)
{
    return getStat(1);
}

u8 Unit::getGuts(void)
{
    return getStat(6);
}

u8 Unit::getLuck(void)
{
    return getStat(5);
}

u8 Unit::getPass(void)
{
    return getStat(2);
}

u8 Unit::getShoot(void)
{
    return getStat(0);
}

u8 Unit::getSpeed(void)
{
    return getStat(4);
}

int Unit::getPositionType(void)
{
    return GetUnitPositionType(this);
}

int Unit::getRoleType(void)
{
    return GetUnitRoleType(this);
}

u8 Unit::getElement(void)
{
    return base.element;
}

u16 Unit::getItemId(int slot)
{
    if (slot < 0 || slot >= 4) {
        return 0;
    }
    return getSaveData()->itemid[slot];
}

int Unit::getExtraCmdCount(void)
{
    int count = 0;
    for (int i = 4; i < 6; i++) {
        if (getSaveData()->spCmd_[i] != 0) {
            count++;
        }
    }
    return count;
}

u16 Unit::getSpCmd(int slot)
{
    if (slot < 0 || slot > 6) {
        return 0;
    }
    return LinkShooter::learnedCommand(getUnitId(), slot, getSaveData()->spCmd_[slot]);
}

u16 Unit::getPartnerNo(int cmdSlot, int partnerSlot)
{
    if (cmdSlot < 0 || cmdSlot > 6) {
        return 0;
    }
    if (partnerSlot < 0 || partnerSlot > 1) {
        return 0;
    }
    u16 partnerNo = getSaveData()->partnerno_[cmdSlot * 2 + partnerSlot];
    if (gGameData.isMultiPlayer == 0) {
        partnerNo &= 0x0FFF;
        if (partnerNo != 0 && getTeamIdx() == 1) {
            partnerNo |= 0x8000;
        }
    }
    return partnerNo;
}

BOOL Unit::setExtraSpCmd(int slot, u16 cmdId, BOOL allowOverwrite)
{
    if (slot != 4 && slot != 5) {
        return FALSE;
    }
    if (!allowOverwrite && getSpCmd(slot) != 0) {
        return FALSE;
    }
    for (int i = 0; i < 6; i++) {
        if (getSpCmd(i) == cmdId) {
            return FALSE;
        }
    }

    u8 initCnt = 0;
    SUnitStatData statData;
    gLogicThink.getUnitStatData(getUnitId(), &statData);
    for (int i = 0; i < 4; i++) {
        if (statData.learnCmd[i].cmdId == cmdId) {
            SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
            if (cmdInfo != NULL) {
                SCommandGrowthTable *tbl = gLogicThink.getCommandGrowthTable(cmdInfo->growthType);
                initCnt = tbl->getInitialCount(statData.learnCmd[i].grade);
            }
        }
    }

    UnitSaveSetSpCmd(getSaveData(), slot, cmdId);
    UnitSaveSetSpCmdCnt(getSaveData(), slot, initCnt);
    return TRUE;
}

BOOL Unit::learnSpCmd(u16 cmdId)
{
    for (int i = 0; i < 4; i++) {
        if (getSpCmd(i) == cmdId) {
            return FALSE;
        }
    }
    for (int i = 0; i < 4; i++) {
        if (getSpCmd(i) == 0) {
            u8 initCnt = 0;
            SUnitStatData statData;
            gLogicThink.getUnitStatData(getUnitId(), &statData);
            for (int j = 0; j < 4; j++) {
                if (statData.learnCmd[j].cmdId == cmdId) {
                    SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
                    if (cmdInfo != NULL) {
                        SCommandGrowthTable *tbl = gLogicThink.getCommandGrowthTable(cmdInfo->growthType);
                        initCnt = tbl->getInitialCount(statData.learnCmd[j].grade);
                    }
                }
            }
            UnitSaveSetSpCmd(getSaveData(), i, cmdId);
            UnitSaveSetSpCmdCnt(getSaveData(), i, initCnt);
            return TRUE;
        }
    }
    return FALSE;
}

BOOL Unit::removeExtraSpCmd(int slot)
{
    if (slot != 4 && slot != 5) {
        return FALSE;
    }
    if (getSpCmd(slot) == 0) {
        return FALSE;
    }
    UnitSaveSetSpCmd(getSaveData(), slot, 0);
    UnitSaveSetSpCmdCnt(getSaveData(), slot, 0);
    return TRUE;
}

void Unit::setSpCmdPartners(int cmdSlot, u16 partner0, u16 partner1)
{
    UnitSaveSetPartnerNo(getSaveData(), cmdSlot, 0, partner0);
    UnitSaveSetPartnerNo(getSaveData(), cmdSlot, 1, partner1);
}

int Unit::getSpCmdSlotUnused(int slot)
{
    (void)slot;
    return 0;
}

int Unit::findSpCmdSlotUnused(u16 cmdId)
{
    for (int i = 0; i < 6; i++) {
        if (getSpCmd(i) == cmdId) {
            return getSpCmdSlotUnused(i);
        }
    }
    return 0;
}

#ifdef NONMATCHING
BOOL Unit::addSpCmdUseCount(u16 cmdId, u8 delta, u8 *outSlot)
{
    if (gGameData.isWirelessMatch == 0 && !gUtilGame->isEventPlaying()) {
        u8 slot = findSpCmdSlot(cmdId);
        if (outSlot != NULL) {
            *outSlot = slot;
        }
        if (slot < 6) {
            SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
            if (cmdInfo == NULL ||
                !((((cmdInfo->category == 5 || cmdInfo->category == 6) ? TRUE : FALSE) || cmdInfo->category == 7) ||
                  cmdInfo->category == 8)) {
                return FALSE;
            }
            if (willSpCmdEvolve(cmdId, slot, delta)) {
                setFieldState(9, 40);
            }
            st_unit_save *sv = getSaveData();
            int nextCnt = sv->spCmdCnt[slot] + delta;
            if (nextCnt > 255) {
                nextCnt = 255;
            }
            UnitSaveSetSpCmdCnt(sv, slot, (u8)nextCnt);
            return TRUE;
        }
    }
    return FALSE;
}
#else
asm BOOL Unit::addSpCmdUseCount(u16 cmdId, u8 delta, u8 *outSlot)
{
    stmfd sp!, {r4, r5, r6, r7, r8, lr}
    ldr r4, =gGameData
    mov r7, r0
    ldrb r0, [r4, #0x1a]
    mov r6, r1
    mov r5, r2
    mov r8, r3
    cmp r0, #0
    bne _retFalse
    ldr r0, =gUtilGame
    ldr r0, [r0]
    bl _ZN9CUtilGame14isEventPlayingEv
    cmp r0, #0
    bne _retFalse
    mov r0, r7
    mov r1, r6
    bl _ZN4Unit13findSpCmdSlotEt
    mov r4, r0
    cmp r8, #0
    strneb r4, [r8]
    cmp r4, #6
    bhs _retFalse
    ldr r0, =gLogicThink
    mov r1, r6
    bl _ZN11CLogicThink14getCommandInfoEi
    cmp r0, #0
    beq _retFalseEarly
    ldrb r1, [r0]
    mov r2, #1
    mov r12, r2
    cmp r1, #5
    cmpne r1, #6
    movne r12, #0
    mov r3, r2
    cmp r12, #0
    bne _chk8
    ldrb r1, [r0]
    cmp r1, #7
    movne r3, #0
_chk8:
    cmp r3, #0
    bne _chkDone
    ldrb r0, [r0]
    cmp r0, #8
    movne r2, #0
_chkDone:
    cmp r2, #0
    bne _doAdd
_retFalseEarly:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_doAdd:
    mov r0, r7
    mov r1, r6
    mov r2, r4
    mov r3, r5
    bl _ZN4Unit15willSpCmdEvolveEthh
    cmp r0, #0
    beq _updateCnt
    mov r0, r7
    mov r1, #9
    mov r2, #0x28
    bl _ZN4Unit13setFieldStateEht
_updateCnt:
    mov r0, r7
    bl _ZN4Unit11getSaveDataEv
    add r1, r0, r4
    ldrb r1, [r1, #0x44]
    add r2, r5, r1
    cmp r2, #0xff
    movgt r2, #0xff
    mov r1, r4
    and r2, r2, #0xff
    bl _Z19UnitSaveSetSpCmdCntP12st_unit_saveih
    mov r0, #1
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
_retFalse:
    mov r0, #0
    ldmfd sp!, {r4, r5, r6, r7, r8, pc}
}
#endif

BOOL Unit::willSpCmdEvolve(u16 cmdId, u8 slot, u8 delta)
{
    SCommandInfo *cmdInfo = gLogicThink.getCommandInfo(cmdId);
    if (cmdInfo == NULL) {
        return FALSE;
    }
    u8 curCnt = getSaveData()->spCmdCnt[slot];
    u8 curGrade = gLogicThink.getCommandGrowthGrade(cmdInfo, curCnt);
    u8 nextGrade = gLogicThink.getCommandGrowthGrade(cmdInfo, (u8)(curCnt + delta));
    return curGrade < nextGrade;
}

u8 Unit::findSpCmdSlot(u16 cmdId)
{
    for (u8 i = 0; i < 6; i++) {
        if (getSpCmd(i) == cmdId) {
            return i;
        }
    }
    return 6;
}

void Unit::addLockFlags(u16 flags)
{
    st_unit_save *sv = getSaveData();
    UnitSaveSetLockFlg(getSaveData(), (u16)(flags | sv->lockFlg));
}

void Unit::removeLockFlags(u16 flags)
{
    st_unit_save *sv = getSaveData();
    UnitSaveSetLockFlg(getSaveData(), (u16)(~flags & sv->lockFlg));
}

BOOL Unit::hasLockFlags(u16 flags)
{
    return (getSaveData()->lockFlg & flags) != 0;
}

BOOL Unit::isLockFlag20(void)
{
    return hasLockFlags(0x20);
}

BOOL Unit::isLockFlag40(void)
{
    return hasLockFlags(0x40);
}

BOOL Unit::isLockFlag80(void)
{
    return hasLockFlags(0x80);
}

BOOL Unit::isLockFlag100(void)
{
    return hasLockFlags(0x100);
}

BOOL Unit::isLockFlag200(void)
{
    return hasLockFlags(0x200);
}

BOOL Unit::isLockFlag400(void)
{
    return hasLockFlags(0x400);
}

BOOL Unit::isLockFlag800(void)
{
    return hasLockFlags(0x800);
}

BOOL Unit::isLockFlag1000(void)
{
    return hasLockFlags(0x1000);
}

void Unit::setWirelessAid(int aid)
{
    if (aid == 0) {
        base.unitNo = (u16)(base.unitNo & ~0xF000);
    } else {
        base.unitNo = (u16)((base.unitNo & ~0xF000) | (0x1000 << (aid - 1)));
    }
}

u16 Unit::getWirelessAid(void)
{
    u16 rawId = getRawUnitId();
    u16 aid = 0;
    if (gGameData.isMultiPlayer == 0) {
        return 0;
    }
    if (rawId & 0x1000) {
        aid = 1;
    } else if (rawId & 0x2000) {
        aid = 2;
    } else if (rawId & 0x4000) {
        aid = 3;
    } else if (rawId & 0x8000) {
        aid = 4;
    }
    return aid;
}

#pragma optimization_level 2
int Unit::getActiveWirelessAid(void)
{
    int aidBitmap = gWirelessUtil.getConnectedAidBitmap();
    u16 aid = getWirelessAid();
    if (aid >= 4) {
        return aid;
    }
    if (!(aidBitmap & (1 << aid))) {
        int teamIdx = GetTeamByWirelessId(aid);
        for (int i = 0; i < 4; i++) {
            if (teamIdx == GetTeamByWirelessId(i) && (aidBitmap & (1 << i))) {
                aid = (u16)i;
                break;
            }
        }
    }
    return aid;
}
#pragma optimization_level 4

u16 Unit::getTeamMatchId(void)
{
    return gGameData.teamMatchIds[getTeamIdx()];
}

int Unit::getTeamIdx(void)
{
    return getSaveData()->teamIdx_;
}

void Unit::setTeamIdx(int teamIdx)
{
    UnitSaveSetTeamIdx(getSaveData(), teamIdx);
}

void Unit::setStatusFlags(u16 flags)
{
    statusFlags = flags;
}

void Unit::addStatusFlags(u16 flags)
{
    statusFlags |= (u16)(flags & 0xFFFF);
}

void Unit::removeStatusFlags(u16 flags)
{
    statusFlags &= (u16)~flags;
}

BOOL Unit::isActive(void)
{
    return (statusFlags & 1) != 0;
}

BOOL Unit::isStatusFlag2(void)
{
    return (statusFlags & 2) != 0;
}

BOOL Unit::isStatusFlag4(void)
{
    return (statusFlags & 4) != 0;
}

BOOL Unit::isOnField(void)
{
    return (statusFlags & 8) != 0;
}

BOOL Unit::isStatusFlag10(void)
{
    return (statusFlags & 0x10) != 0;
}

BOOL Unit::isHomeSide(void)
{
    return (statusFlags & 0x20) != 0;
}

BOOL Unit::isAwaySide(void)
{
    return (statusFlags & 0x40) != 0;
}

BOOL Unit::isGoalkeeper(void)
{
    return (statusFlags & 0x80) != 0;
}

BOOL Unit::isStatusFlag100(void)
{
    return (statusFlags & 0x100) != 0;
}

BOOL Unit::isStatusFlag200(void)
{
    return (statusFlags & 0x200) != 0;
}

BOOL Unit::isStatusFlag400(void)
{
    return (statusFlags & 0x400) != 0;
}

BOOL Unit::isStunned(void)
{
    BOOL ret = FALSE;
    if (thinkState != NULL && thinkState->stunTimer > 0) {
        ret = TRUE;
    }
    return ret;
}

BOOL Unit::isFieldFlag4000(void)
{
    return (fieldPresence->flags & 0x4000) != 0;
}

BOOL Unit::isFieldFlag20(void)
{
    return (fieldPresence->flags & 0x20) != 0;
}

void Unit::setGamesPlayed(int games)
{
    if (games > 9999) {
        games = 9999;
    } else if (games < 0) {
        games = 0;
    }
    UnitSaveSetGame(getSaveData(), (u16)games);
}

void Unit::incrementGamesPlayed(void)
{
    setGamesPlayed(getSaveData()->game + 1);
}

void Unit::setGoalsScored(int goals)
{
    if (goals > 9999) {
        goals = 9999;
    } else if (goals < 0) {
        goals = 0;
    }
    UnitSaveSetGoal(getSaveData(), (u16)goals);
}

void Unit::incrementGoalsScored(void)
{
    setGoalsScored(getSaveData()->goal + 1);
}

u8 Unit::getPositionIdx(int mode)
{
    switch (mode) {
    case 1:
        return getNormalPositionIdx();
    case 2:
        return getHostPositionIdx();
    case 3:
        return getClientPositionIdx();
    case 0:
    default:
        if (gLogicThink.isWirelessBattleHost()) {
            return getHostPositionIdx();
        }
        if (gLogicThink.isWirelessBattleClient()) {
            return getClientPositionIdx();
        }
        return getNormalPositionIdx();
    }
}

u8 Unit::getHostPositionIdx(void)
{
    return getSaveData()->positionIdx_;
}

u8 Unit::getNormalPositionIdx(void)
{
    return getSaveData()->positionIdx_;
}

u8 Unit::getClientPositionIdx(void)
{
    return getSaveData()->positionIdx_;
}

void Unit::setPositionIdx(int posIdx, int mode)
{
    switch (mode) {
    case 1:
        setNormalPositionIdx(posIdx);
        return;
    case 2:
        setHostPositionIdx(posIdx);
        return;
    case 3:
        setClientPositionIdx(posIdx);
        return;
    case 0:
    default:
        if (gLogicThink.isWirelessBattleHost()) {
            setHostPositionIdx(posIdx);
            return;
        }
        if (gLogicThink.isWirelessBattleClient()) {
            setClientPositionIdx(posIdx);
            return;
        }
        setNormalPositionIdx(posIdx);
        return;
    }
}

void Unit::setHostPositionIdx(int posIdx)
{
    UnitSaveSetHostPositionIdx(getSaveData(), posIdx);
}

void Unit::setNormalPositionIdx(int posIdx)
{
    UnitSaveSetPositionIdx(getSaveData(), posIdx);
}

void Unit::setClientPositionIdx(int posIdx)
{
    UnitSaveSetClientPositionIdx(getSaveData(), posIdx);
}

u8 Unit::getUniformNo(BOOL useCached)
{
    if (useCached) {
        return uniformNo;
    }
    return getSaveData()->uniformno;
}

void Unit::setUniformNo(u8 num, BOOL cacheOnly)
{
    if (cacheOnly) {
        uniformNo = num;
        return;
    }
    UnitSaveSetUniformNo(getSaveData(), num);
    uniformNo = num;
}

BOOL Unit::isActionLocked(void)
{
    BOOL ret = FALSE;
    if (thinkState != NULL && thinkState->stateLock != 0) {
        ret = TRUE;
    }
    return ret;
}

BOOL Unit::canAct(void)
{
    BOOL result = FALSE;
    if (!isActionLocked()) {
        BOOL ready = FALSE;
        if (thinkState != NULL && thinkState->freezeTimer <= 0) {
            ready = TRUE;
        }
        if (ready) {
            result = TRUE;
        }
    }
    return result;
}

void Unit::setThinkAction(int action)
{
    if (action < 0 || action >= 0x34) {
        return;
    }
    if (thinkState != NULL) {
        thinkState->thinkAction = (u16)action;
    }
}

u16 Unit::getThinkAction(void)
{
    return thinkState->thinkAction;
}

void Unit::setStunTimer(s16 timer)
{
    if (timer < 0) {
        timer = 0;
    }
    thinkState->stunTimer = timer;
}

void Unit::clearWaypoints(void)
{
    if (thinkState == NULL) {
        return;
    }
    thinkState->waypointIdx = 0;
    thinkState->waypointCount = 0;
    thinkState->targetUnitIdx = -1;
}

void Unit::addFieldFlags(u16 flags)
{
    fieldPresence->flags |= (u16)(flags & 0xFFFF);
}

void Unit::removeFieldFlags(u16 flags)
{
    fieldPresence->flags &= (u16)~flags;
}

void Unit::setDirection(u8 dir, BOOL updateAngle)
{
    fieldPresence->direction = dir;
    if (updateAngle) {
        fieldPresence->angle = DirectionToAngle(dir);
    }
}

BOOL Unit::isFieldFlag4(void)
{
    return (fieldPresence->flags & 4) != 0;
}

BOOL Unit::isFieldFlag8(void)
{
    return (fieldPresence->flags & 8) != 0;
}

BOOL Unit::isFieldFlag1(void)
{
    return (fieldPresence->flags & 1) != 0;
}

BOOL Unit::isFieldFlag2(void)
{
    return (fieldPresence->flags & 2) != 0;
}

BOOL Unit::isFieldFlag10(void)
{
    return (fieldPresence->flags & 0x10) != 0;
}

BOOL Unit::isFieldFlag400(void)
{
    return (fieldPresence->flags & 0x400) != 0;
}

void Unit::setFieldState(u8 state, u16 duration)
{
    SUnitFieldPresence *fp = fieldPresence;
    if (fp == NULL) {
        return;
    }
    if (fp->state == 3 && (state == 2 || state == 8)) {
        return;
    }
    if (fp->state != 9) {
        fp->state = state;
        fp->stateTimer = duration;
        fp->stateTime = 0;
    }
}

void Unit::flipFieldSide(void)
{
    SUnitFieldPresence *fp = fieldPresence;
    FlipFieldPosition(&fp->pos);
    fp->dispDirection = (u8)((fp->dispDirection + 4) % 8);
    fp->angle += 0x8000;
    fp->direction = (u8)((fp->direction + 4) % 8);
    if (isHomeSide()) {
        removeStatusFlags(0x20);
    } else {
        addStatusFlags(0x20);
    }
    for (int i = 0; i < thinkState->waypointCount && i < 10; i++) {
        FlipFieldPosition(&thinkState->waypoints[i]);
    }
}

s8 Unit::getFieldActionParam(void)
{
    return fieldPresence->actionParam;
}

void Unit::fullHeal(void)
{
    setCurrentSt(getMaxSt());
    setCurrentTp(getMaxTp());
}

st_unit_save *Unit::getSaveData(void)
{
    return save;
}

BOOL Unit::hasNoSaveData(void)
{
    return save == NULL;
}

#define UNIT_SAVE_WRITE(save, stmt)                                                   \
    do {                                                                              \
        if (gLogicThink.isUnitSaveCrcDisabled() || !gActiveUnitMan->isManagedSave(save)) { \
            stmt;                                                                     \
        } else {                                                                      \
            gLogicThink.verifyUnitSaveCrc(save);                                      \
            stmt;                                                                     \
            gLogicThink.updateUnitSaveCrc(save);                                      \
        }                                                                             \
    } while (0)

void UnitSaveSetExp(st_unit_save *save, u32 exp)
{
    UNIT_SAVE_WRITE(save, save->exp = exp);
}

void UnitSaveSetUnitNo(st_unit_save *save, u16 unitNo)
{
    UNIT_SAVE_WRITE(save, save->unitNo = unitNo);
}

void UnitSaveSetGoal(st_unit_save *save, u16 goal)
{
    UNIT_SAVE_WRITE(save, save->goal = goal);
}

void UnitSaveSetGame(st_unit_save *save, u16 game)
{
    UNIT_SAVE_WRITE(save, save->game = game);
}

void UnitSaveSetWearNo(st_unit_save *save, u16 wearNo)
{
    UNIT_SAVE_WRITE(save, save->wearNo = wearNo);
}

void UnitSaveSetItemId(st_unit_save *save, int slot, u16 itemId)
{
    UNIT_SAVE_WRITE(save, save->itemid[slot] = itemId);
}

void UnitSaveSetStMaxAdjust(st_unit_save *save, s16 adjust)
{
    UNIT_SAVE_WRITE(save, save->stmax_adjust_ = adjust);
}

void UnitSaveSetTpMaxAdjust(st_unit_save *save, s16 adjust)
{
    UNIT_SAVE_WRITE(save, save->tpmax_adjust_ = adjust);
}

void UnitSaveSetPartnerNo(st_unit_save *save, int cmdSlot, int partnerSlot, u16 partnerNo)
{
    UNIT_SAVE_WRITE(save, save->partnerno_[cmdSlot * 2 + partnerSlot] = partnerNo);
}

void UnitSaveSetStCurrent(st_unit_save *save, s16 st)
{
    UNIT_SAVE_WRITE(save, save->st_current_ = st);
}

void UnitSaveSetTpCurrent(st_unit_save *save, s16 tp)
{
    UNIT_SAVE_WRITE(save, save->tp_current_ = tp);
}

void UnitSaveAddLockFlags(st_unit_save *save, u16 flags)
{
    UNIT_SAVE_WRITE(save, save->lockFlg |= (u16)(flags & 0xFFFF));
}

void UnitSaveRemoveLockFlags(st_unit_save *save, u16 flags)
{
    UNIT_SAVE_WRITE(save, save->lockFlg &= (u16)~flags);
}

void UnitSaveSetPartnersWirelessAid(st_unit_save *save, int aid)
{
    UNIT_SAVE_WRITE(save, {
        for (int i = 0; i < 12; i++) {
            if (aid == 0) {
                save->partnerno_[i] = (u16)(save->partnerno_[i] & ~0xF000);
            } else {
                save->partnerno_[i] = (u16)((save->partnerno_[i] & ~0xF000) | (0x1000 << (aid - 1)));
            }
        }
    });
}

void UnitSaveSetSpCmd(st_unit_save *save, int slot, u16 cmdId)
{
    UNIT_SAVE_WRITE(save, save->spCmd_[slot] = cmdId);
}

void UnitSaveSetSpCmdCnt(st_unit_save *save, int slot, u8 cnt)
{
    UNIT_SAVE_WRITE(save, save->spCmdCnt[slot] = cnt);
}

void UnitSaveSetLv(st_unit_save *save, u8 lv)
{
    UNIT_SAVE_WRITE(save, save->lv = lv);
}

void UnitSaveSetSchoolNo(st_unit_save *save, u8 schoolNo)
{
    UNIT_SAVE_WRITE(save, save->schoolNo = schoolNo);
}

void UnitSaveSetShootAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->shoot_adjust_ = adjust);
}

void UnitSaveSetDribbleAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->dribble_adjust_ = adjust);
}

void UnitSaveSetDefenseAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->defense_adjust_ = adjust);
}

void UnitSaveSetPassAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->pass_adjust_ = adjust);
}

void UnitSaveSetSpeedAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->speed_adjust_ = adjust);
}

void UnitSaveSetGutsAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->guts_adjust_ = adjust);
}

void UnitSaveSetLuckAdjust(st_unit_save *save, s8 adjust)
{
    UNIT_SAVE_WRITE(save, save->luck_adjust_ = adjust);
}

void UnitSaveSetTeamIdx(st_unit_save *save, int teamIdx)
{
    UNIT_SAVE_WRITE(save, save->teamIdx_ = (u8)teamIdx);
}

void UnitSaveSetPositionIdx(st_unit_save *save, int posIdx)
{
    UNIT_SAVE_WRITE(save, save->positionIdx_ = posIdx);
}

void UnitSaveSetUniformNo(st_unit_save *save, u8 uniformNo)
{
    UNIT_SAVE_WRITE(save, save->uniformno = uniformNo);
}

void UnitSaveSetLockFlg(st_unit_save *save, u16 lockFlg)
{
    UNIT_SAVE_WRITE(save, save->lockFlg = lockFlg);
}

void UnitSaveSetHostPositionIdx(st_unit_save *save, int posIdx)
{
    UNIT_SAVE_WRITE(save, save->positionIdx_ = posIdx);
}

void UnitSaveSetTrainingCount(st_unit_save *save, u8 count)
{
    UNIT_SAVE_WRITE(save, save->training_count = count);
}

void UnitSaveSetClientPositionIdx(st_unit_save *save, int posIdx)
{
    UNIT_SAVE_WRITE(save, save->positionIdx_ = posIdx);
}

void UnitSaveSetRateFlag(st_unit_save *save, u8 rateFlag)
{
    UNIT_SAVE_WRITE(save, save->rate_flag_ = rateFlag);
}

void UnitSaveSetShootPercent(st_unit_save *save, u8 pct)
{
    UNIT_SAVE_WRITE(save, save->shoot_percent_ = pct);
}

void UnitSaveSetPassPercent(st_unit_save *save, u8 pct)
{
    UNIT_SAVE_WRITE(save, save->pass_percent_ = pct);
}

void UnitSaveSetSkillPercent(st_unit_save *save, u8 pct)
{
    UNIT_SAVE_WRITE(save, save->skill_percent_ = pct);
}

void UnitSaveSetMovePercent(st_unit_save *save, u8 pct)
{
    UNIT_SAVE_WRITE(save, save->move_percent_ = pct);
}

void UnitSaveClear(st_unit_save *save)
{
    UNIT_SAVE_WRITE(save, MI_CpuFill8(save, 0, sizeof(st_unit_save)));
}

void UnitSaveCopy(st_unit_save *dst, const st_unit_save *src)
{
    UNIT_SAVE_WRITE(dst, MI_CpuCopy8(src, dst, sizeof(st_unit_save)));
}
