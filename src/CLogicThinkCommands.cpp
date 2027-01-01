// clang-format off
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
// clang-format on

namespace {

enum ZealShot {
    ZealRocket = 449,
    ZealShadow = 476,
    ZealBeyond = 492
};

bool squadKnowsZealShot(Unit *shooter)
{
    int team = shooter->getTeamIdx();
    for (int position = 1; position <= 16; ++position) {
        Unit *member = FindUnitByTeamAndPos(team, position, 0);
        if (!member || member->getTeamIdx() != team) {
            continue;
        }
        for (int slot = 0; slot < 6; ++slot) {
            int move = member->getSpCmd(slot);
            if (move == ZealShadow || move == ZealBeyond) {
                return true;
            }
        }
    }
    return false;
}

bool matchesCommandFilter(const SCommandInfo &move, int category, int flags)
{
    if (flags & 0x40) {
        AntiShootRecord *record = gUtilGame->getCurrentAntiShootRecord();
        if (record->blockerDuel == 1 && !(move.chainFlags & 6)) {
            return false;
        }
        return record->keeperDuel != 1 || (move.chainFlags & 8);
    }
    if (flags & 0x20) {
        return move.category == 7 && (move.chainFlags & 1);
    }
    return move.category == category;
}

}

BOOL CLogicThink::canUnitAffordCommand(Unit *unit, int cmdId, int *outFailReason)
{
    SCommandInfo *move = getCommandInfo(cmdId);
    int reason = 0;
    if (!move || !move->category || move->baseTpCost < 0) {
        reason = 3;
    } else if (unit->getCurrentTp() < move->calcEffectiveTpCost(unit)) {
        reason = 4;
    } else if (cmdId == ZealRocket && !squadKnowsZealShot(unit)) {
        reason = 8;
    } else if (move->partnerCount && unit->findSpCmdSlot(cmdId) < 6) {
        u16 partners[2];
        if (!resolveCommandPartners(unit, cmdId, partners)) {
            reason = 8;
        }
    }
    if (outFailReason) {
        *outFailReason = reason;
    }
    return reason == 0;
}

int CLogicThink::selectBestUnitCmd(Unit *unit, int category, int index, int flags, int isFever)
{
    int count = 0;
    for (int slot = 0; slot < 6; ++slot) {
        int cmdId = unit->getSpCmd(slot);
        if (!cmdId) {
            continue;
        }
        SCommandInfo *move = getCommandInfo(cmdId);
        if (!move || (!isFever && unit->getSpCmdSlotUnused(slot))) {
            continue;
        }
        if (!matchesCommandFilter(*move, category, flags)) {
            continue;
        }
        if (cmdId == ZealRocket && !squadKnowsZealShot(unit)) {
            continue;
        }
        if (count++ == index) {
            return cmdId;
        }
    }
    return 0;
}
