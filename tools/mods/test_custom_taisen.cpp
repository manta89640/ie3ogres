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
    openShroud(shroud);
    openEnglishClubs(clubs);
    assert(shroud.gameOK[0] == (0x7dau << 21));
    assert(clubs.gameOK[0] == ((0x3fu << 21) | (1u << 28)));
    assert(!shroud.gameOK[1] && !clubs.gameOK[1] && !canScoutShroud(shroud));
    shroud.result_ary[23].battleData = 1 << 5;
    assert(canScoutShroud(shroud));
    openShroud(shroud);
    assert(!shroud.gameOK[1]);
    shroud.result_ary[23].battleData = 0;
    shroud.result_ary[28].battleData = 1 << 5;
    assert(canScoutShroud(shroud));
    openShroud(shroud);
    assert(shroud.gameOK[1] == (1u << 31));
    shroud.result_ary[31].battleData = 1 << 5;
    openShroud(shroud);
    assert(shroud.gameOK[1] == (3u << 30));
    shroud.result_ary[30].battleData = 1 << 5;
    openShroud(shroud);
    assert(shroud.gameOK[1] == (7u << 29));

    shroud.result_ary[22].battleData = 1 << 5;
    openShroud(shroud);
    assert(shroud.gameOK[1] == ((7u << 29) | (1u << 27)));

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
