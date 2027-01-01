// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
// clang-format on

enum {
    Raion = 468,
    KaenIppitsu = 483,
    RaiouInferno = 487,
    TempestBreak = 496,
    NeoTempest = 510
};

static bool isTempestShot(int command)
{
    return command == TempestBreak || command == NeoTempest;
}

static bool fillsTempestRole(int shooter, int partner, int role)
{
    if (shooter != ELEMENT_FIRE && shooter != ELEMENT_WOOD && shooter != ELEMENT_EARTH) {
        return false;
    }
    if (role == 1) {
        return partner == (shooter == ELEMENT_WOOD ? ELEMENT_FIRE : ELEMENT_WOOD);
    }
    return role == 2 && partner == (shooter == ELEMENT_EARTH ? ELEMENT_FIRE : ELEMENT_EARTH);
}

int CLogicThink::checkCommandPartner(Unit *user, int command, Unit *candidate, BOOL onField, int role)
{
    if (command != RaiouInferno && !isTempestShot(command)) {
        return checkStandardPartner(user, command, candidate, onField, role);
    }
    if (!user || !candidate || user->getRawUnitId() == candidate->getRawUnitId() ||
        user->getTeamIdx() != candidate->getTeamIdx()) {
        return 6;
    }
    if (onField && !candidate->isOnField()) {
        return 2;
    }
    if (isTempestShot(command)) {
        return fillsTempestRole(user->getElement(), candidate->getElement(), role) ? 0 : 4;
    }
    const int requiredMove = role == 1 ? KaenIppitsu : Raion;
    return candidate->findSpCmdSlot(requiredMove) < 6 ? 0 : 4;
}

BOOL CLogicThink::resolveSlotPartners(Unit *user, int slot, u16 partners[2], BOOL onField)
{
    int command = user ? user->getSpCmd(slot) : 0;
    if (!partners || (command != RaiouInferno && !isTempestShot(command))) {
        return resolveStandardPartners(user, slot, partners, onField);
    }

    partners[0] = partners[1] = 0;
    Unit *candidates[13];
    int count = 0;
    for (int i = 0; i < 2; ++i) {
        u16 saved = user->getPartnerNo(slot, i);
        if (saved) {
            candidates[count++] = FindActiveUnitByNo(saved, FALSE);
        }
    }

    int ids[11];
    fx32 distances[11];
    for (int pass = 0; pass < 2; ++pass) {
        if (pass == 1) {
            if (!onField || !user->isOnField() || !gUtilGame) {
                return FALSE;
            }
            FieldPos *pos = (FieldPos *)gUtilGame->getUnitFieldPosByIdx(user->companionIdx, FALSE);
            if (!pos) {
                return FALSE;
            }
            int nearby = gUtilGame->findNearestUnitsToPos(pos, 11, ids, distances, 0x60001, user);
            for (int i = 0; i < nearby; ++i) {
                candidates[count++] = GetUnit(ids[i]);
            }
        }

        for (int i = 0; i < count; ++i) {
            Unit *first = candidates[i];
            if (checkCommandPartner(user, command, first, onField, 1)) {
                continue;
            }
            for (int j = 0; j < count; ++j) {
                Unit *second = candidates[j];
                if (!checkCommandPartner(user, command, second, onField, 2) &&
                    second->getRawUnitId() != first->getRawUnitId()) {
                    partners[0] = first->getRawUnitId();
                    partners[1] = second->getRawUnitId();
                    return TRUE;
                }
            }
        }
    }
    return FALSE;
}
