#pragma once

namespace CustomTaisen {

enum ExtremeSlot {
    Kanpeki = 21, AnotherValley = 22, CityGate = 23, UltimaHand = 24, DeathBloom = 25,
    Senbatsu = 26, Constellations = 27, Shroud = 28, GhostValley = 29, Villains = 30, Kagami = 31, LegacyShroud = 32
};
enum EnglishSlot { Eastleigh = 21, City = 26, PrimeLegend = 27, England = 28 };

inline bool won(const st_save_match_result &route, int slot)
{
    return ((route.result_ary[slot].battleData >> 5) & 0xff) != 0;
}

inline bool canScoutShroud(const st_save_match_result &route)
{
    int previous = route.result_ary[LegacyShroud].battleData ? LegacyShroud : CityGate;
    return won(route, Shroud) || won(route, previous);
}

inline void unlockAfterWin(st_save_match_result &route, int from, int to)
{
    if (won(route, from)) {
        route.gameOK[1] |= 1u << to;
    }
}

inline void openExtreme(st_save_match_result &route)
{
    // Slot 23 held Shroud on early saves. A nonzero archive marks the one-time transfer.
    u16 &archive = route.result_ary[LegacyShroud].battleData;
    if (!archive) {
        archive = route.result_ary[CityGate].battleData | 1;
        route.result_ary[CityGate].battleData = 0;
        route.gameOK[1] &= ~(1ULL << CityGate);
    }
    route.gameOK[0] |= (1u << AnotherValley) | (1u << CityGate) | (1u << Constellations) |
                       (1u << UltimaHand) | (1u << DeathBloom) | (1u << Senbatsu) |
                       (1u << Shroud) | (1u << Kagami) | (1u << Villains) | (1u << GhostValley) | (1u << Kanpeki);
    unlockAfterWin(route, AnotherValley, CityGate);
    unlockAfterWin(route, CityGate, Constellations);
    unlockAfterWin(route, Constellations, Shroud);
    u16 &prize = route.result_ary[UltimaHand].battleData;
    if (won(route, Shroud)) {
        route.gameOK[1] |= (1u << UltimaHand) | (1u << Kagami);
        if ((prize >> 13) == 0) {
            prize |= 1u << 13;
        }
    } else if (!(prize & 0x1000)) {
        // Older saves could unlock the chest by beating Constellations alone.
        prize &= 0x1fff;
        route.gameOK[1] &= ~(1ULL << UltimaHand);
    }
    unlockAfterWin(route, Kagami, Villains);
    unlockAfterWin(route, Villains, GhostValley);
    unlockAfterWin(route, GhostValley, Senbatsu);
}

inline void openEnglishClubs(st_save_match_result &route)
{
    route.gameOK[0] |= (0x3fu << Eastleigh) | (1u << England);
    unlockAfterWin(route, City, England);
    // Prime Legend still depends on City's S rank alone.
    u16 &prize = route.result_ary[PrimeLegend].battleData;
    if (((route.result_ary[City].battleData >> 2) & 7) == 3 && (prize >> 13) < 2) {
        prize = (prize & 0x1fff) | (2 << 13);
        route.gameOK[1] |= 1u << PrimeLegend;
    }
}

}
