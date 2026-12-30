// clang-format off
#include <nitro.h>
#include "CUtilGame.hpp"
#include "CUnitMan.hpp"
#include "EliteTactics.hpp"
#include "CLogicThink.hpp"
#include "GameData.hpp"
#include "random.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
// clang-format on

#ifndef NONMATCHING
extern "C" {
void _ZN4Unit12getCurrentTpEv(void);
void _ZN4Unit15getPositionTypeEv(void);
void _ZN4Unit8getSpCmdEi(void);
void _ZN11CLogicThink14getCommandInfoEi(void);
void _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit(void);
void _ZN6Random5RandAEm(void);
void _ZN4Unit8getMaxTpEv(void);
void _ZN4Unit8getMaxStEv(void);
void _ZN4Unit12getCurrentStEv(void);
extern u32 gHalfTimeLimits[];
}
#endif

void CUtilGame::snapshotActiveRosterIds(void)
{
    MI_CpuFill8(this->activeRosterIds, 0, sizeof(this->activeRosterIds));

    int posMode = gLogicThink.isMiniBattle() ? 2 : 1;
    for (int i = 0; i < 32; i++) {
        Unit *unit = GetUnit(i);
        if (unit == NULL || !unit->isActive()) {
            continue;
        }
        int posIdx = unit->getPositionIdx(posMode);
        if (posIdx < 1 || posIdx > 16) {
            continue;
        }
        int slot = (unit->getTeamIdx() << 4) + (posIdx - 1);
        this->activeRosterIds[slot] = unit->getRawUnitId();
    }
}

BOOL CUtilGame::isTeamKeeperRequired(int sideIdx)
{
    BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();
    if (info->isSpecialRuleEnabled() && info->isTeamKeeperRequired(sideIdx)) {
        return TRUE;
    }
    return FALSE;
}

int CUtilGame::getMaxTeamPlayers(int teamIdx)
{
    BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();
    int maxPlayers = info->maxTeamPlayers[teamIdx];
    if (maxPlayers == 0) {
        maxPlayers = 11;
    }
    return maxPlayers;
}

int CUtilGame::getMinTeamPlayers(int teamIdx)
{
    BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();
    u8 minPlayers = this->minTeamPlayers[teamIdx];
    if (minPlayers == 0) {
        return 1;
    }
    if (gLogicThink.ignoreMinPlayersFlag != 0) {
        return 1;
    }
    u8 maxPlayers = info->maxTeamPlayers[teamIdx];
    if (minPlayers >= maxPlayers) {
        minPlayers = maxPlayers;
    }
    return minPlayers;
}

int CUtilGame::validateTeamRoster(int teamIdx)
{
    s8 zoneIdx = getBallZoneIdx();
    rebuildThinkUnitTable();

    if (countActiveTeamUnits(teamIdx) + gLogicThink.countInjuredTeamUnits(teamIdx) >
        getMaxTeamPlayers(teamIdx)) {
        return 1;
    }
    if (countActiveTeamUnits(teamIdx) + gLogicThink.countInjuredTeamUnits(teamIdx) <
        getMinTeamPlayers(teamIdx)) {
        return 2;
    }
    if (isTeamKeeperRequired(getTeamPitchSide(teamIdx)) && getPkGoalkeeper(teamIdx) == NULL) {
        return 4;
    }

    int pos;
    for (pos = 12; pos <= 16; pos++) {
        Unit *unit = FindActiveUnitByNo(this->activeRosterIds[(teamIdx << 4) + (pos - 1)], 0);
        if (unit != NULL) {
            IsFieldPositionIdx(unit->getPositionIdx(0));
        }
    }

    if (isZoneThrowInOrCorner(zoneIdx) || isZoneFreeKickOrGoalKick(zoneIdx)) {
        setupSetPieceUnits(zoneIdx);
    }
    this->setPieceUnitIdx = -1;
    return 0;
}

void CUtilGame::resetSetPieceUnit(void)
{
    this->setPieceUnitIdx = -1;
}

#pragma optimization_level 2
fx32 CUtilGame::getMatchRuleTargetX(int teamIdx)
{
    SFormationSlot *bestSlot = NULL;
    BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();

    switch (info->targetPosRule) {
    case 4:
    case 5: {
        SFormationSlot *slot;
        int pos;
        int side = getTeamPitchSide(teamIdx);
        if (info->targetPosRule == 4) {
            side = GetOppositePitchSide(side);
        }
        for (pos = 1; pos <= 11; pos++) {
            slot = getFormationSlot(teamIdx, pos);
            if (slot != NULL && slot->isSlotActive()) {
                if (bestSlot == NULL) {
                    bestSlot = slot;
                } else if (isYCoordAheadOnSide(slot->posY, bestSlot->posY, side)) {
                    bestSlot = slot;
                }
            }
        }
        if (bestSlot != NULL) {
            return bestSlot->posX;
        }
        break;
    }
    case 3:
        bestSlot = getFormationSlot(teamIdx, 1);
        if (bestSlot != NULL && bestSlot->isSlotActive()) {
            return bestSlot->posX;
        }
        break;
    case 2:
        return getFieldCenterX();
    case 1: {
        int oppSide = GetOppositePitchSide(getTeamPitchSide(teamIdx));
        fx32 *bounds = getFieldAreaBounds(2, oppSide);
        return (teamIdx == 0) ? bounds[0] : bounds[2];
    }
    case 6: {
        int oppSide = getTeamPitchSide(GetOpponentTeamIdxByIdx(teamIdx));
        return gFieldEnvData.goalCenterPos[oppSide][0];
    }
    }

    return gFieldEnvData.fieldOrigin[0];
}
#pragma optimization_level reset

fx32 CUtilGame::getFieldCenterX(void)
{
    return (gFieldEnvData.fieldBounds[0] + gFieldEnvData.fieldBounds[2]) >> 1;
}

fx32 CUtilGame::getFieldCenterY(void)
{
    return (gFieldEnvData.fieldBounds[1] + gFieldEnvData.fieldBounds[3]) >> 1;
}

#pragma optimization_level 2
fx32 CUtilGame::getMatchRuleTargetY(int teamIdx)
{
    SFormationSlot *bestSlot = NULL;
    BattleRuleInfo *info = gLogicThink.getCurrentBattleInfo();

    switch (info->targetPosRule) {
    case 4:
    case 5: {
        SFormationSlot *slot;
        int pos;
        int side = getTeamPitchSide(teamIdx);
        if (info->targetPosRule == 4) {
            side = GetOppositePitchSide(side);
        }
        for (pos = 1; pos <= 11; pos++) {
            slot = getFormationSlot(teamIdx, pos);
            if (slot != NULL && slot->isSlotActive()) {
                if (bestSlot == NULL) {
                    bestSlot = slot;
                } else if (isYCoordAheadOnSide(slot->posY, bestSlot->posY, side)) {
                    bestSlot = slot;
                }
            }
        }
        if (bestSlot != NULL) {
            return bestSlot->posY;
        }
        break;
    }
    case 3:
        bestSlot = getFormationSlot(teamIdx, 1);
        if (bestSlot->isSlotActive()) {
            return bestSlot->posY;
        }
        break;
    case 2:
        return getFieldCenterY();
    case 1: {
        int oppSide = GetOppositePitchSide(getTeamPitchSide(teamIdx));
        fx32 *bounds = getFieldAreaBounds(2, oppSide);
        return (oppSide == 1) ? bounds[3] : bounds[1];
    }
    case 6: {
        int oppSide = getTeamPitchSide(GetOpponentTeamIdxByIdx(teamIdx));
        return gFieldEnvData.goalCenterPos[oppSide][1];
    }
    }

    return gFieldEnvData.fieldOrigin[1];
}
#pragma optimization_level reset

static int benchValue(Unit *player)
{
    int stat = player->getDefense();
    if (player->getPositionType() == 4) stat = player->getShoot();
    if (player->getPositionType() == 3) stat = player->getPass();
    return EliteTactics::substitutionValue(player->getCurrentTp(), player->getMaxTp(),
                                         player->getCurrentSt(), player->getMaxSt(), stat);
}

#pragma opt_common_subs off
BOOL CUtilGame::tryCpuAutoSubstitution(int teamIdx)
{
    s8 benchCount = gLogicThink.countTeamRosterUnits(teamIdx) - 11;
    if (gLogicThink.isMiniBattle() || benchCount <= 0) {
        return FALSE;
    }

    BOOL elite = isEliteOpponent(teamIdx);
    int bestGain = 0;
    Unit *replace = NULL, *substitute = NULL;
    int outSlot = 0, inSlot = 0;
    s16 i, j;
    for (i = 0; i < 11; i++) {
        Unit *outUnit = FindActiveUnitByNo(gLogicThink.getTeamRosterUnitNo(teamIdx, i + 1), 0);
        if (outUnit == NULL) {
            continue;
        }
        if (!outUnit->isAwaySide()) {
            return FALSE;
        }
        if (!checkCpuSubCondition(outUnit, NULL, FALSE)) {
            continue;
        }

        for (j = 0; j < benchCount; j++) {
            Unit *inUnit = FindActiveUnitByNo(gLogicThink.getTeamRosterUnitNo(teamIdx, j + 12), 0);
            if (inUnit == NULL) {
                continue;
            }
            if (!checkCpuSubCondition(inUnit, outUnit, TRUE)) {
                continue;
            }
            if (elite) {
                int gain = benchValue(inUnit) - benchValue(outUnit);
                if (gain > bestGain) {
                    bestGain = gain;
                    replace = outUnit;
                    substitute = inUnit;
                    outSlot = i + 1;
                    inSlot = j + 12;
                }
                continue;
            }
            addSubstitutionPair(outUnit, inUnit);
            outUnit->cpuSubRule = 1;
            inUnit->cpuSubRule = 1;
            gLogicThink.swapTeamRosterSlots(teamIdx, i + 1, j + 12);
            return TRUE;
        }
    }

    if (replace) {
        addSubstitutionPair(replace, substitute);
        replace->cpuSubRule = substitute->cpuSubRule = 1;
        gLogicThink.swapTeamRosterSlots(teamIdx, outSlot, inSlot);
        return TRUE;
    }
    return FALSE;
}
#pragma opt_common_subs reset

#ifdef NONMATCHING
#pragma optimization_level 2
#pragma opt_common_subs off
#pragma opt_propagation off
BOOL CUtilGame::checkCpuSubCondition(Unit *unit, Unit *outUnit, BOOL isIncoming)
{
    CGameData *gameData = &gGameData;
    if (unit == NULL) {
        return FALSE;
    }

    int curTp;
    u8 rule = unit->cpuSubRule;
    curTp = unit->getCurrentTp();
    if (rule >= 28) {
        return FALSE;
    }
    if (rule == 1) {
        return FALSE;
    }

    if (rule >= 24 && rule <= 27) {
        if (outUnit == NULL) {
            return FALSE;
        }
        int targetPos = rule - 23;
        return targetPos == outUnit->getPositionType();
    }

    if (outUnit != NULL && unit->getPositionType() != outUnit->getPositionType()) {
        return FALSE;
    }

    if (rule == 0) {
        s8 i;
        s8 cmdCount = 0;
        for (i = 5; i >= 0; i--) {
            int cmdId = unit->getSpCmd(i);
            if (cmdId > 0) {
                SCommandInfo *info = gLogicThink.getCommandInfo(cmdId);
                if (info != NULL) {
                    cmdCount++;
                    if (isIncoming == (curTp > info->calcEffectiveTpCost(unit))) {
                        return TRUE;
                    }
                }
            }
        }
        if (cmdCount == 0) {
            cmdCount = Random::RandA(10);
        }
        return cmdCount == 0;
    }

    if (rule >= 14 && rule <= 23) {
        int curPeriod = gameData->getMatchPeriod();
        s8 idx = rule - 14;
        s8 sub = idx % 5;
        s8 baseHalf = (idx / 5) * 2;
        int targetPeriod = baseHalf + (sub / 3);
        curPeriod--;
        if (targetPeriod > curPeriod) {
            return FALSE;
        }
        if (targetPeriod < curPeriod) {
            return TRUE;
        }
        switch (sub) {
        case 0:
        case 3: {
            u32 limit = gGameData.halfTimeLimits[gameData->getMatchPeriod() - 1];
            return (limit >> 1) <= gameData->matchFlags;
        }
        case 1:
        case 4: {
            u32 third = gGameData.halfTimeLimits[gameData->getMatchPeriod() - 1] / 3;
            return (third * 2) <= gameData->matchFlags;
        }
        case 2:
            if (baseHalf < curPeriod) {
                return TRUE;
            }
            return FALSE;
        default:
            return FALSE;
        }
    }

    s8 tier = (rule - 2) % 3;
    s8 pct = (tier == 0) ? 3 : ((tier == 1) ? 5 : 8);

    s16 tpThresh = (pct * unit->getMaxTp()) / 10;
    s16 gpThresh = (pct * unit->getMaxSt()) / 10;
    u8 mask = ((rule - 2) / 3) + 1;
    s8 matched = 0;

    if (mask & 5) {
        if (isIncoming != (curTp <= tpThresh)) {
            matched++;
        }
    }
    if (mask & 6) {
        if (isIncoming != (unit->getCurrentSt() <= gpThresh)) {
            matched++;
        }
    }

    if (matched > 0) {
        if (mask != 3) {
            return TRUE;
        }
        if (matched >= 2) {
            return TRUE;
        }
    }
    return FALSE;
}
#pragma opt_propagation reset
#pragma opt_common_subs reset
#pragma optimization_level reset
#else
asm BOOL CUtilGame::checkCpuSubCondition(Unit *unit, Unit *outUnit, BOOL isIncoming)
{
    stmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, lr}
    ldr r4, =gGameData
    movs r9, r1
    mov r11, #0
    mov r8, r2
    mov r7, r3
    mov r10, #1
    moveq r0, r11
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    ldrb r6, [r9, #0x83]
    mov r0, r9
    bl _ZN4Unit12getCurrentTpEv
    mov r5, r0
    cmp r6, #0x1c
    movhs r0, r11
    ldmhsfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #1
    moveq r0, r11
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #0x18
    blo L_5DE0
    cmp r6, #0x1b
    bhi L_5DE0
    cmp r8, #0
    moveq r0, r11
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    mov r0, r8
    sub r4, r6, #0x17
    bl _ZN4Unit15getPositionTypeEv
    cmp r4, r0
    moveq r0, r10
    movne r0, r11
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_5DE0:
    cmp r8, #0
    beq L_5E0C
    mov r0, r9
    bl _ZN4Unit15getPositionTypeEv
    str r0, [sp]
    mov r0, r8
    bl _ZN4Unit15getPositionTypeEv
    ldr r1, [sp]
    cmp r1, r0
    movne r0, #0
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_5E0C:
    cmp r6, #0
    bne L_5EB4
    mov r8, #0
    mov r6, #5
    ldr r4, =gLogicThink
    b L_5E84
L_5E24:
    mov r0, r9
    mov r1, r6
    bl _ZN4Unit8getSpCmdEi
    mov r1, r0
    cmp r1, #0
    ble L_5E78
    mov r0, r4
    bl _ZN11CLogicThink14getCommandInfoEi
    cmp r0, #0
    beq L_5E78
    add r1, r8, #1
    mov r2, r1, lsl #0x18
    mov r1, r9
    mov r8, r2, asr #0x18
    bl _ZN12SCommandInfo19calcEffectiveTpCostEP4Unit
    cmp r5, r0
    movgt r0, r10
    movle r0, r11
    cmp r7, r0
    moveq r0, #1
    ldmeqfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_5E78:
    sub r0, r6, #1
    mov r0, r0, lsl #0x18
    mov r6, r0, asr #0x18
L_5E84:
    cmp r6, #0
    bge L_5E24
    cmp r8, #0
    bne L_5EA4
    mov r0, #0xa
    bl _ZN6Random5RandAEm
    mov r0, r0, lsl #0x18
    mov r8, r0, asr #0x18
L_5EA4:
    mov r0, #1
    cmp r8, #0
    movne r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_5EB4:
    cmp r6, #0xe
    blo L_6104
    cmp r6, #0x17
    bhi L_6104
    ldrb r0, [r4, #0x8f]
    cmp r0, #2
    movls r0, #1
    bls L_5F34
    cmp r0, #3
    blo L_5EE8
    cmp r0, #5
    movls r0, #2
    bls L_5F34
L_5EE8:
    ldrb r0, [r4, #0x8f]
    cmp r0, #6
    blo L_5F00
    cmp r0, #8
    movls r0, #3
    bls L_5F34
L_5F00:
    ldrb r0, [r4, #0x8f]
    cmp r0, #9
    blo L_5F18
    cmp r0, #0xb
    movls r0, #4
    bls L_5F34
L_5F18:
    ldrb r0, [r4, #0x8f]
    cmp r0, #0xc
    blo L_5F30
    cmp r0, #0xe
    movls r0, #5
    bls L_5F34
L_5F30:
    mvn r0, #0
L_5F34:
    sub r1, r6, #0xe
    mov r2, r1, lsl #0x18
    mov r8, r2, asr #0x18
    ldr r7, =0x66666667
    mov r6, r8, lsr #0x1f
    smull r1, r3, r7, r8
    add r3, r6, r3, asr #1
    mov r1, #5
    smull r3, r5, r1, r3
    rsb r3, r3, r2, asr #24
    mov r1, r3, lsl #0x18
    smull r2, r3, r7, r8
    add r3, r6, r3, asr #1
    mov r2, r3, lsl #0x19
    ldr r3, =0x55555556
    mov r6, r1, asr #0x18
    smull r1, r5, r3, r6
    add r5, r5, r6, lsr #31
    sub r3, r0, #1
    add r0, r5, r2, asr #24
    cmp r0, r3
    mov r1, r2, asr #0x18
    movgt r0, #0
    ldmgtfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r0, r3
    movlt r0, #1
    ldmltfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r6, #4
    addls pc, pc, r6, lsl #2
    b L_60FC
    b L_5FC0
    b L_6050
    b L_60EC
    b L_5FC0
    b L_6050
L_5FC0:
    ldrb r0, [r4, #0x8f]
    cmp r0, #2
    movls r1, #1
    bls L_6030
    cmp r0, #3
    blo L_5FE4
    cmp r0, #5
    movls r1, #2
    bls L_6030
L_5FE4:
    ldrb r0, [r4, #0x8f]
    cmp r0, #6
    blo L_5FFC
    cmp r0, #8
    movls r1, #3
    bls L_6030
L_5FFC:
    ldrb r0, [r4, #0x8f]
    cmp r0, #9
    blo L_6014
    cmp r0, #0xb
    movls r1, #4
    bls L_6030
L_6014:
    ldrb r0, [r4, #0x8f]
    cmp r0, #0xc
    blo L_602C
    cmp r0, #0xe
    movls r1, #5
    bls L_6030
L_602C:
    mvn r1, #0
L_6030:
    ldr r0, =gHalfTimeLimits
    sub r1, r1, #1
    ldr r1, [r0, r1, lsl #2]
    ldr r0, [r4]
    cmp r0, r1, lsr #1
    movhs r0, #1
    movlo r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_6050:
    ldrb r0, [r4, #0x8f]
    cmp r0, #2
    movls r1, #1
    bls L_60C0
    cmp r0, #3
    blo L_6074
    cmp r0, #5
    movls r1, #2
    bls L_60C0
L_6074:
    ldrb r0, [r4, #0x8f]
    cmp r0, #6
    blo L_608C
    cmp r0, #8
    movls r1, #3
    bls L_60C0
L_608C:
    ldrb r0, [r4, #0x8f]
    cmp r0, #9
    blo L_60A4
    cmp r0, #0xb
    movls r1, #4
    bls L_60C0
L_60A4:
    ldrb r0, [r4, #0x8f]
    cmp r0, #0xc
    blo L_60BC
    cmp r0, #0xe
    movls r1, #5
    bls L_60C0
L_60BC:
    mvn r1, #0
L_60C0:
    ldr r0, =gHalfTimeLimits
    sub r1, r1, #1
    ldr r2, [r0, r1, lsl #2]
    ldr r0, =0xAAAAAAAB
    umull r0, r1, r2, r0
    ldr r0, [r4]
    mov r1, r1, lsr #1
    cmp r0, r1, lsl #1
    movhs r0, #1
    movlo r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_60EC:
    mov r0, #1
    cmp r1, r3
    movge r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_60FC:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_6104:
    ldr r1, =0x55555556
    sub r2, r6, #2
    smull r0, r3, r1, r2
    add r3, r3, r2, lsr #31
    mov r4, #3
    smull r0, r1, r4, r3
    sub r3, r2, r0
    mov r0, r3, lsl #0x18
    movs r0, r0, asr #0x18
    movne r4, #5
    cmpne r0, #1
    movne r4, #8
    mov r1, r4, lsl #0x18
    mov r0, r9
    mov r4, r1, asr #0x18
    bl _ZN4Unit8getMaxTpEv
    mul r1, r4, r0
    ldr r10, =0x66666667
    mov r0, r1, lsr #0x1f
    smull r1, r2, r10, r1
    add r2, r0, r2, asr #2
    mov r0, r9
    mov r8, r2, lsl #0x10
    bl _ZN4Unit8getMaxStEv
    ldr r2, =0x55555556
    sub r3, r6, #2
    mul r0, r4, r0
    smull r1, r4, r2, r3
    add r4, r4, r3, lsr #31
    add r1, r4, #1
    and r6, r1, #0xff
    smull r1, r2, r10, r0
    mov r0, r0, lsr #0x1f
    add r2, r0, r2, asr #2
    tst r6, #5
    mov r10, r2, lsl #0x10
    mov r4, #0
    beq L_61B8
    mov r0, #1
    cmp r5, r8, asr #16
    movgt r0, r4
    cmp r7, r0
    addne r0, r4, #1
    movne r0, r0, lsl #0x18
    movne r4, r0, asr #0x18
L_61B8:
    tst r6, #6
    beq L_61E4
    mov r0, r9
    bl _ZN4Unit12getCurrentStEv
    cmp r0, r10, asr #16
    movle r0, #1
    movgt r0, #0
    cmp r7, r0
    addne r0, r4, #1
    movne r0, r0, lsl #0x18
    movne r4, r0, asr #0x18
L_61E4:
    cmp r4, #0
    ble L_6204
    cmp r6, #3
    movne r0, #1
    ldmnefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
    cmp r4, #2
    movge r0, #1
    ldmgefd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
L_6204:
    mov r0, #0
    ldmfd sp!, {r3, r4, r5, r6, r7, r8, r9, r10, r11, pc}
}
#endif
