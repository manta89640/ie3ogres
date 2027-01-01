#include <cassert>
#include <cstdint>

using u16 = uint16_t;
struct st_save_match_result {
    struct { u16 battleData; } result_ary[33];
    uint64_t gameOK[2];
};

#include "CustomTaisen.hpp"

int main()
{
    using namespace CustomTaisen;
    st_save_match_result shroud = {}, clubs = {};
    openExtreme(shroud);
    openEnglishClubs(clubs);
    assert(shroud.gameOK[0] == (0x7ffu << 21));
    assert(clubs.gameOK[0] == ((0x3fu << 21) | (1u << 28)));
    assert(!shroud.gameOK[1] && !clubs.gameOK[1] && !canScoutShroud(shroud));
    st_save_match_result legacy = {};
    legacy.result_ary[23].battleData = 1 << 5;
    legacy.gameOK[1] = (1u << 23) | (1u << Constellations);
    assert(canScoutShroud(legacy));
    openExtreme(legacy);
    assert(canScoutShroud(legacy) && !won(legacy, CityGate));
    assert(legacy.gameOK[1] == (1u << Constellations));
    st_save_match_result fresh = {};
    fresh.result_ary[AnotherValley].battleData = 1 << 5;
    openExtreme(fresh);
    assert(fresh.gameOK[1] == (1u << CityGate));
    fresh.result_ary[CityGate].battleData = 1 << 5;
    openExtreme(fresh);
    assert(fresh.gameOK[1] == ((1u << CityGate) | (1u << Constellations)));
    assert(!canScoutShroud(fresh));
    st_save_match_result old = {};
    old.result_ary[Constellations].battleData = 1 << 5;
    old.result_ary[UltimaHand].battleData = 2 << 13;
    old.gameOK[1] = 1u << UltimaHand;
    openExtreme(old);
    assert(old.gameOK[1] == (1u << Shroud));
    assert(!old.result_ary[UltimaHand].battleData);
    old.result_ary[UltimaHand].battleData = 0x7800;
    openExtreme(old);
    assert(old.result_ary[UltimaHand].battleData == 0x7800);
    old.result_ary[Shroud].battleData = 1 << 5;
    openExtreme(old);
    assert(old.result_ary[UltimaHand].battleData == 0x7800);

    shroud.result_ary[28].battleData = 1 << 5;
    assert(canScoutShroud(shroud));
    openExtreme(shroud);
    const unsigned chest = 1u << UltimaHand;
    assert(shroud.gameOK[1] == (chest | (1u << 31)));
    assert(shroud.result_ary[UltimaHand].battleData == (1 << 13));
    shroud.result_ary[31].battleData = 1 << 5;
    openExtreme(shroud);
    assert(shroud.gameOK[1] == (chest | (3u << 30)));
    shroud.result_ary[30].battleData = 1 << 5;
    openExtreme(shroud);
    assert(shroud.gameOK[1] == (chest | (7u << 29)));

    shroud.result_ary[22].battleData = 1 << 5;
    openExtreme(shroud);
    assert(shroud.gameOK[1] == (chest | (7u << 29) | (1u << CityGate)));

    assert(!(shroud.gameOK[1] & (1u << Senbatsu)));
    shroud.result_ary[GhostValley].battleData = 1 << 5;
    openExtreme(shroud);
    assert(shroud.gameOK[1] & (1u << Senbatsu));

    clubs.result_ary[26].battleData = (1 << 5) | (2 << 2);
    openEnglishClubs(clubs);
    assert(clubs.gameOK[1] == (1u << 28));
    clubs.result_ary[26].battleData = (2 << 5) | (3 << 2);
    openEnglishClubs(clubs);
    assert(clubs.gameOK[1] == (3u << 27));
    assert(clubs.result_ary[27].battleData == (2 << 13));
    clubs.result_ary[27].battleData = 3 << 13;
    openEnglishClubs(clubs);
    assert(clubs.result_ary[27].battleData == (3 << 13));
}
