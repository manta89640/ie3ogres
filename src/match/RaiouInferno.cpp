// clang-format off
#include "CUtilGame.hpp"
#include "CLogicThink.hpp"
// clang-format on

enum {
    Raion = 468,
    KaenIppitsu = 483,
    TwinRaion = 486,
    RaiouInferno = 487
};

int CLogicThink::checkCommandPartner(Unit *user, int command, Unit *candidate, BOOL onField, int role)
{
    if (command != RaiouInferno) {
        return checkStandardPartner(user, command, candidate, onField, role);
    }
    if (!user || !candidate || user->getRawUnitId() == candidate->getRawUnitId() ||
        user->getTeamIdx() != candidate->getTeamIdx()) {
        return 6;
    }
    if (onField && !candidate->isOnField()) {
        return 2;
    }
    if (role == 1) {
        return candidate->findSpCmdSlot(KaenIppitsu) < 6 ? 0 : 4;
    }
    if (user->findSpCmdSlot(TwinRaion) < 6 || candidate->findSpCmdSlot(TwinRaion) < 6) {
        return 0;
    }
    return user->findSpCmdSlot(Raion) < 6 && candidate->findSpCmdSlot(Raion) < 6 ? 0 : 4;
}

BOOL CLogicThink::resolveSlotPartners(Unit *user, int slot, u16 partners[2], BOOL onField)
{
    if (!user || !partners || user->getSpCmd(slot) != RaiouInferno) {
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
            Unit *finisher = candidates[i];
            if (checkCommandPartner(user, RaiouInferno, finisher, onField, 1)) {
                continue;
            }
            for (int j = 0; j < count; ++j) {
                Unit *lion = candidates[j];
                if (!checkCommandPartner(user, RaiouInferno, lion, onField, 2) &&
                    lion->getRawUnitId() != finisher->getRawUnitId()) {
                    partners[0] = finisher->getRawUnitId();
                    partners[1] = lion->getRawUnitId();
                    return TRUE;
                }
            }
        }
    }
    return FALSE;
}
